"""Run from repository root: python pace_epa_replay.py [schedule features team_plays pairs finals]."""
from collections import deque
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.linear_model import Ridge
import market_model as base

ADJ = ['adj_off_epa_diff', 'adj_def_epa_diff', 'adj_off_success_diff', 'adj_def_success_diff']
ROOT = Path('data/auto_market')
SNAP = ROOT/'snapshots'
DEFAULT = [SNAP/'20261208T161901946372Z/schedule_asof.csv.gz',
           SNAP/'20261208T013044057120Z/epa_features_asof.csv.gz',
           SNAP/'20261208T013044057120Z/epa_team_games_asof.csv.gz',
           ROOT/'total_shadow/pairs.csv', ROOT/'grading/final_scores.csv']


def assemble(schedule, features, counts, last_year):
    games = base.read_games(schedule)
    games = games[games.season.le(last_year)].dropna(subset=['actual_margin','spread_line']).copy()
    games = games.merge(pd.read_csv(features)[['game_id'] + ADJ], how='left', validate='one_to_one')
    plays = counts.set_index(['game_id','posteam'], verify_integrity=True).plays
    for _, season in games.groupby('season'):
        history = {}
        for _, slate in season.groupby('gameday', sort=True):
            for row in slate.itertuples():
                teams = [row.home_team,row.away_team]
                prior = [history.get(team, [60]) for team in teams]
                assert all(np.isfinite(list(values)).all() for values in prior), row.game_id
                pace = np.mean([np.mean(values) for values in prior])
                games.loc[row.Index,'pace_epa'] = (pace-60)*row.adj_off_epa_diff
            for row in slate.itertuples():
                for team in [row.home_team,row.away_team]:
                    history.setdefault(team,deque(maxlen=4)).append(plays.get((row.game_id,team),np.nan))
    return games


def replay(games, year):
    train = games[games.season < year]
    test = games[games.season == year].copy()
    inputs = base.INPUTS + ADJ
    for name, extra in [('primary',[]), ('total',['total_line']), ('pace',['total_line','pace_epa'])]:
        cols = inputs + extra
        assert all(np.isfinite(data[cols]).all().all() for data in (train,test))
        model = base.make_pipeline(base.SimpleImputer(strategy='median'), base.StandardScaler(), Ridge(alpha=1000))
        model.fit(train[cols], train.actual_margin-train.spread_line)
        edge = np.clip(.25*model.predict(test[cols]),-2,2)
        assert (np.abs(edge)>1e-10).all()
        test[name+'_side'] = np.where(edge>0,test.home_team,test.away_team)
        test[name] = np.sign(edge)*np.sign(test.actual_margin-test.spread_line)
    return test


def record(s):
    return tuple(int(s.eq(v).sum()) for v in (1,-1,0))


def run(schedule, features, team_games, pairs, finals):
    past = pd.read_csv('carryover_team_game_epa.csv')
    hist = assemble('strength_games_snapshot.csv','strength_epa_features.csv',past,2025)
    current = assemble(schedule,features,pd.concat([past,pd.read_csv(team_games)]),2026)
    rows = pd.concat([replay(hist,y) for y in range(2021,2026)]+[replay(current,2026)])
    assert rows.game_id.is_unique
    changes = rows[rows.total_side != rows.pace_side]
    changes[['game_id','spread_line','actual_margin','total_side','pace_side','pace']].to_csv('pace_epa_changes.csv',index=False)
    for label,g in [('2021-25',rows[rows.season<2026]), *rows.groupby('season')]:
        print(label,len(g),*[record(g[k]) for k in ('primary','total','pace')])
        for k in ('total','primary'):
            changed = g[g[k+'_side'] != g.pace_side]
            print('  changed vs',k,record(changed.pace))
        w,l,_ = record(g.pace)
        print('  Wilson 95%',binomtest(w,w+l).proportion_ci(method='wilson'))
    f = pd.read_csv(pairs).merge(pd.read_csv(finals),on=['provider_event_id','home_team','away_team'],
                                how='left',suffixes=('','_final'),validate='one_to_one')
    captured, created, listed = [pd.to_datetime(f[c],utc=True) for c in
                                ['captured_at_utc','forecast_created_at_utc','kickoff_utc']]
    assert f.game_id.is_unique and ((captured<=created)&(created<listed)).all()
    print('Pending',len(f[f.home_score.isna()]))
    f=f.dropna(subset=['home_score','away_score']).copy()
    assert (created.loc[f.index]<pd.to_datetime(f.kickoff_utc_final,utc=True)).all()
    for k,col in [('primary','baseline_margin'),('total','predicted_home_margin')]:
        edge=f[col]+f.home_line
        assert edge.abs().gt(1e-10).all()
        f[k]=np.sign(edge)*np.sign(f.home_score-f.away_score+f.home_line)
    for label,g in [('all',f),*f.groupby(f.game_id.str.split('_').str[1])]:
        print('timestamped',label,len(g),record(g.primary),record(g.total))

if __name__ == '__main__':
    run(*(sys.argv[1:] or DEFAULT))
