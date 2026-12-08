"""Run from the repository root. Optional arguments: 2026 schedule, features, pairs, finals."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.linear_model import Ridge

import market_model as base

ADJ = ['adj_off_epa_diff', 'adj_def_epa_diff', 'adj_off_success_diff', 'adj_def_success_diff']
ROOT = Path('data/auto_market')


def replay(schedule, features, years):
    games = base.read_games(schedule).merge(pd.read_csv(features)[['game_id'] + ADJ],
                                            on='game_id', validate='one_to_one')
    games = games.dropna(subset=['actual_margin', 'spread_line'])
    frames = []
    for year in years:
        train = games[games.season < year]
        test = games[games.season == year].copy()
        if year == 2026:
            test = test[test.week <= 13].copy()
        test['cutoff'] = train.total_line.median()
        for name, extra in [('primary', []), ('with_total', ['total_line'])]:
            columns = base.INPUTS + ADJ + extra
            assert all(np.isfinite(f[columns]).all().all() for f in (train, test))
            model = base.make_pipeline(base.SimpleImputer(strategy='median'), base.StandardScaler(), Ridge(alpha=1000))
            model.fit(train[columns], train.actual_margin - train.spread_line)
            test[name] = test.spread_line + np.clip(.25 * model.predict(test[columns]), -2, 2)
        frames.append(test)
    return pd.concat(frames)


def grade(frame):
    g = frame.copy()
    g['low_total'] = g.total_line < g.cutoff
    g['challenger'] = np.where(g.low_total, g.with_total, g.primary)
    for arm in ['primary','with_total','challenger']:
        edge = g[arm] - g.spread_line
        assert edge.abs().gt(1e-10).all()
        g[arm+'_side'] = np.where(edge > 0,g.home_team,g.away_team)
        g[arm+'_grade'] = np.sign(edge) * np.sign(g.actual_margin-g.spread_line)
    return g


def saved_pairs(pairs, finals, cutoff):
    f = pd.read_csv(pairs).merge(pd.read_csv(finals),on=['provider_event_id','home_team','away_team'],
                                suffixes=('','_final'),validate='one_to_one')
    captured, created, start = [pd.to_datetime(f[c],utc=True) for c in
                               ['captured_at_utc','forecast_created_at_utc','kickoff_utc_final']]
    assert ((captured <= created) & (created < start)).all()
    return f.assign(primary=f.baseline_margin,with_total=f.predicted_home_margin,cutoff=cutoff,
                    spread_line=-f.home_line,actual_margin=f.home_score-f.away_score,
                    week=f.game_id.str.split('_').str[1].astype(int))


def record(s):
    return tuple(int(s.eq(v).sum()) for v in (1,-1,0))


if __name__ == '__main__':
    paths = sys.argv[1:] or [ROOT/'snapshots/20261208T161901946372Z/schedule_asof.csv.gz',
        ROOT/'snapshots/20261208T013044057120Z/epa_features_asof.csv.gz',ROOT/'total_shadow/pairs.csv',
        ROOT/'grading/final_scores.csv']
    hist = replay('strength_games_snapshot.csv','strength_epa_features.csv',range(2021,2026))
    current = replay(*paths[:2],[2026])
    live = saved_pairs(*paths[2:],current.cutoff.iloc[0])
    rows = []
    for period, frame in [('historical',hist),('2026 replay',current),('saved pairs',live)]:
        g = grade(frame)
        assert g.game_id.is_unique
        diff = g.primary_side != g.with_total_side
        print(period,len(g), sorted(g.cutoff.unique()),[record(g[n+'_grade']) for n in ['primary','with_total','challenger']])
        for arm in ['primary','with_total']:
            changed = g[g[arm+'_side'] != g.challenger_side]
            print('versus',arm, record(changed.challenger_grade))
        if period=='historical':
            print(g.groupby('season').challenger_grade.apply(record))
        if period=='saved pairs':
            print(g.groupby('week')[['primary_grade','with_total_grade','challenger_grade']].agg(record))
        rows.append(g.loc[diff,['game_id','spread_line','total_line','cutoff','actual_margin','primary_side',
                                'with_total_side','challenger_side','challenger_grade']].assign(period=period))
        w,l,_ = record(g.challenger_grade)
        print('95% Wilson',binomtest(w,w+l).proportion_ci(method='wilson'))
    pd.concat(rows).to_csv('low_total_disagreements.csv',index=False)
