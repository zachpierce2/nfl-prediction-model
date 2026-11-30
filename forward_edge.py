"""Forward-only, 2026 three-way comparison at the primary forecast's original quote."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import expit, logit, softmax

ROOT = Path('data/auto_market')
OUT = ROOT / 'primary/edge_forward_2026'
REFERENCE = ROOT / 'snapshots/20261130T043236303041Z/schedule_raw.csv.gz'
# Frozen coefficient trained on 2020-25 out-of-fold predictions in historical_edge_audit.py.
WEIGHT = 0.2191830313916171
ARMS = ('primary', 'challenger', 'price_rule')


def utc(value):
    return pd.Timestamp(value).tz_convert('UTC')


def implied(raw):
    price = float(raw)
    if not np.isfinite(price) or abs(price) < 100 or not price.is_integer():
        raise ValueError('Invalid American odds')
    return 100/(price+100) if price > 0 else price/(price-100)


def side(value, fallback):
    return 'home' if value > 0 else 'away' if value < 0 else fallback


def capture(row, history, created):
    line = -float(row.home_line)
    if line != float(row.away_line) or not utc(row.captured_at_utc) <= utc(row.forecast_created_at_utc) <= created < utc(row.kickoff_utc):
        raise ValueError('Mismatched line or invalid forecast time')
    margins = history.home_score.to_numpy() - history.away_score.to_numpy()
    log_weights = -.5*((history.spread_line.to_numpy()-line)/3)**2
    target = float(row.predicted_home_margin)
    shift = brentq(lambda k: softmax(log_weights+k*margins) @ margins-target, -2, 2)
    mass = softmax(log_weights+shift*margins)
    model = mass[margins>line].sum()/mass[margins!=line].sum()
    h, a = implied(row.home_price_american), implied(row.away_price_american)
    market = h/(h+a)
    prob = expit(logit(market)+WEIGHT*(logit(model)-logit(market)))
    primary = side(target-line, 'none')
    record = {k: getattr(row,k) for k in ('game_id','quote_id','home_team','away_team','sportsbook',
              'home_line','home_price_american','away_price_american','forecast_created_at_utc',
              'captured_at_utc','kickoff_utc','predicted_home_margin')}
    return dict(record, locked_utc=created.isoformat(), primary=primary, challenger=side(prob-.5,primary),
                price_rule=side(market-.5,primary), raw_home_probability=model, market_home_probability=market,
                challenger_home_probability=prob, reliability=WEIGHT)


def report(records, grades):
    rows = []
    for record in records:
        key = (record['game_id'],record['quote_id'])
        if key not in grades:
            continue
        g = grades[key]
        if not utc(record['locked_utc']) < utc(g.kickoff_utc):
            continue
        if float(record['home_line']) != float(g.home_line):
            raise ValueError('Settlement spread mismatch')
        margin = float(g.actual_home_margin)+float(g.home_line)
        def settle(arm):
            if record[arm] == 'none':
                return 'no_pick'
            value = margin if record[arm]=='home' else -margin
            return 'win' if value>0 else 'loss' if value<0 else 'push'
        rows.append(dict(game_id=key[0], **{arm:settle(arm) for arm in ARMS}))
    return dict(locked=len(records), graded=len(rows), results=rows,
                records={arm:{v:sum(r[arm]==v for r in rows) for v in ('win','loss','push','no_pick')} for arm in ARMS},
                disagreements={arm:{'won':sum(r['challenger']=='win' and r[arm]=='loss' for r in rows),
                                     'lost':sum(r['challenger']=='loss' and r[arm]=='win' for r in rows)}
                               for arm in ('primary','price_rule')})


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    ledger = OUT/'forecasts.json'
    records = json.loads(ledger.read_text()) if ledger.exists() else []
    seen = {r['game_id'] for r in records}
    history = pd.read_csv(REFERENCE, low_memory=False).query('2017 <= season <= 2025').dropna(
        subset=['home_score','away_score','spread_line'])
    forecasts = pd.read_csv(ROOT/'primary/forecasts.csv', dtype=str)
    if forecasts.game_id.duplicated().any() or len(seen)!=len(records):
        raise ValueError('Duplicate forecasts')
    for row in forecasts.itertuples():
        now = datetime.now(timezone.utc)
        if row.game_id.startswith('2026_') and row.game_id not in seen and now < utc(row.kickoff_utc):
            candidate = capture(row, history, now)
            finished = datetime.now(timezone.utc)
            if finished < utc(row.kickoff_utc):
                candidate['locked_utc'] = finished.isoformat()
                records.append(candidate)
    grades = pd.read_csv(ROOT/'epa_shadow/graded_predictions.csv')
    indexed = {(g.game_id,g.quote_id):g for g in grades.itertuples()}
    for path, data in [(ledger,records),(OUT/'summary.json',report(records,indexed))]:
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(data, indent=2, allow_nan=False)+'\n')
        os.replace(tmp,path)


if __name__ == '__main__':
    run()
