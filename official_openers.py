"""Prospective primary-model picks at confirmed DraftKings opening spreads."""
import gzip
import json
from collections import Counter
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

import auto_market as auto
import epa_shadow as epa
import grade_market as grader
import market_model as model
import opening_tracker

ROOT = auto.ROOT / 'primary' / 'official_openers'


def confirmed(payload, quote, event_id):
    games = payload.get('header', {}).get('competitions', [])
    if len(games) != 1:
        return False
    game = games[0]
    if (str(game['id']) != event_id or game['status']['type']['state'] != 'pre'
            or auto.utc(game['date']) != auto.utc(quote['kickoff_utc'])):
        return False
    teams = {c['homeAway']: auto.NAMES.get(c['team']['displayName']) for c in game['competitors']}
    if teams != {'home': quote['home_team'], 'away': quote['away_team']}:
        return False
    books = [item for item in payload.get('pickcenter', [])
             if item['provider']['name'].lower().replace(' ', '') == 'draftkings']
    if len(books) != 1:
        return False
    spread = books[0].get('pointSpread', {})
    for side in ('home', 'away'):
        for label in ('open', 'close'):  # ESPN calls the current pregame column "close".
            value = spread.get(side, {}).get(label, {}).get('line')
            if value is None:
                return False
            line = 0 if str(value).upper() in ('PK', 'PICK', 'EVEN') else float(value)
            if line != quote[side + '_line']:
                return False
    return True


def capture(events, schedule, schedule_path, captured, folder):
    first = {r['event'] for r in opening_tracker.read(opening_tracker.ROOT/'first_seen.csv')
             if r['snapshot'] == folder.name and r['status'] in ('eligible', 'missing_total')}
    archived = {r['game_id'] for r in grader.read_rows(ROOT/'forecasts.csv')}
    pending = [dict(e, bookmakers=[b for b in e['bookmakers'] if b['key'] == 'draftkings'])
               for e in events if e['id'] in first]
    quotes, _ = auto.match_quotes(pending, schedule, captured, folder.name, max_days=None)
    games = None
    for q in quotes:
        if q['game_id'] in archived:
            continue
        try:
            eid = str(int(schedule.loc[schedule.game_id.eq(q['game_id']), 'espn'].item()))
            url = 'https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=' + eid
            raw, _ = auto.download(url, 'DraftKings opener verification')
            if raw.startswith(b'\x1f\x8b'):
                raw = gzip.decompress(raw)
            if not confirmed(json.loads(raw), q, eid):
                continue
            if games is None:
                history = model.read_games(schedule_path)
                path = folder/'epa_features_asof.csv.gz'
                features = pd.read_csv(path) if path.exists() else epa.live_features(history, folder)[0]
                games = history.merge(features[['game_id'] + epa.ADJ], on='game_id', validate='one_to_one')
            game = games.loc[games.game_id.eq(q['game_id'])].copy()
            game['spread_line'] = -q['home_line']
            train = games[games.season.lt(game.season.item())].dropna(subset=['actual_margin', 'spread_line'])
            if (game.actual_margin.notna().any() or len(train) < 500
                    or not all(np.isfinite(d[epa.ADJ]).all().all() for d in (game, train))):
                continue
            cols = model.INPUTS + epa.ADJ
            fit = model.make_pipeline(model.SimpleImputer(strategy='median'), model.StandardScaler(),
                                      epa.Ridge(alpha=1000.))
            fit.fit(train[cols], train.actual_margin - train.spread_line)
            margin = -q['home_line'] + float(np.clip(.25 * fit.predict(game[cols])[0], -2., 2.))
            now = datetime.now(timezone.utc)
            if not captured <= now < auto.utc(q['kickoff_utc']) or now-captured > timedelta(minutes=30):
                continue
            evidence = folder / ('official_opener_' + eid + '.json.gz')
            evidence.write_bytes(gzip.compress(raw))
            row = dict(q, model_version=epa.VERSION, predicted_home_margin=margin,
                       forecast_created_at_utc=auto.stamp(now), verification_url=url,
                       verification_sha256=auto.digest(raw), evidence=str(evidence))
            auto.archive_rows(ROOT/'forecasts.csv', list(row), [row], 'game_id')
        except (KeyError, ValueError, RuntimeError, OSError) as exc:
            print(f"::warning::Opening pick unavailable for {q['game_id']}: {type(exc).__name__}")


def report():
    rows = grader.read_rows(ROOT/'forecasts.csv')
    finals = grader.read_rows(grader.ROOT/'final_scores.csv')
    now = datetime.now(timezone.utc)
    grades = []
    for row in rows:
        final = grader.match(row, finals, [row])
        if final:
            grades.append(grader.grade(row, final, now))
    ROOT.mkdir(exist_ok=True, parents=True)
    auto.archive_rows(ROOT/'grades.csv', grader.GRADE_FIELDS, grades, 'game_id')
    carryover = grader.read_rows(ROOT/'carryover.csv')
    ids = [g['game_id'] for g in carryover + rows]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate game in official ATS record')
    counts = Counter(g['ats_result'] for g in carryover + grades)
    wins, losses, pushes = (counts[k] for k in ('WIN', 'LOSS', 'PUSH'))
    record = dict(carryover_games=len(carryover), verified_openers_graded=len(grades), wins=wins, losses=losses, pushes=pushes, pending=len(rows)-len(grades),
                  no_lean=counts['NO_LEAN'], ats_pct=round(100*wins/(wins+losses), 2) if wins+losses else None)
    (ROOT/'record.json').write_text(json.dumps(record, indent=2)+'\n')
    return (f"# Official ATS record — market + EPA\n\n"
            f"Market + EPA: {wins} wins, {losses} losses, {pushes} pushes. "
            f"{record['pending']} pending. {counts['NO_LEAN']} no lean.\n\n"
            f"Includes {len(carryover)} archived picks from 2026 Weeks 11–12 and Chiefs–Rams on December 3, graded at their original spreads. For subsequent games, "
            "the first observed DraftKings quote must match ESPN’s DraftKings opening and current "
            "spreads on both sides. Picks are saved before kickoff.\n")
