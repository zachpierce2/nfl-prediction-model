"""Run at repository root with python pass_mix.py (optionally pass the six archived inputs in order)."""
from collections import defaultdict, deque
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.linear_model import Ridge
import market_model as base

ROOT = Path('data/auto_market')
SNAP = ROOT/'snapshots/20261215T120107528738Z'
DEFAULT = [SNAP/'advanced/team_aggregates_asof.csv.gz', SNAP/'epa_features_asof.csv.gz',
           SNAP/'schedule_asof.csv.gz',ROOT/'total_shadow/pairs.csv',ROOT/'grading/final_scores.csv',
           ROOT/'primary/weekly_ats_ledger.csv']
ADJ = ['adj_off_epa_diff','adj_def_epa_diff','adj_off_success_diff','adj_def_success_diff']
COUNTS = ['dropbacks','rushes','pass_explosives','rush_explosives']


def interaction(off, defense):
    if not off or not defense:
        return 0.
    passes, runs = np.sum(off,axis=0)[:2]
    dp, dr, xp, xr = np.sum(defense,axis=0)
    if min(passes+runs,dp,dr) == 0:
        return 0.
    return (passes/(passes+runs)-.60)*(xp/dp-xr/dr)


def frame(schedule, features, counts, max_year):
    games = base.read_games(schedule).dropna(subset=['spread_line','actual_margin'])
    games = games[games.season.le(max_year)]
    games = games.merge(pd.read_csv(features)[['game_id']+ADJ],how='left',validate='one_to_one')
    for _, season in games.groupby('season'):
        offense = defaultdict(lambda:deque(maxlen=4))
        defense = defaultdict(lambda:deque(maxlen=4))
        for _, day in season.groupby('gameday',sort=True):
            for row in day.itertuples():
                h,a = row.home_team,row.away_team
                games.loc[row.Index,'matchup'] = interaction(offense[h],defense[a])-interaction(offense[a],defense[h])
            for row in day.itertuples():
                for team,opp in [(row.home_team,row.away_team),(row.away_team,row.home_team)]:
                    values = counts.loc[(row.game_id,team,opp)].to_numpy()
                    assert np.isfinite(values).all()
                    offense[team].append(values)
                    defense[opp].append(values)
    return games


def score(data,year):
    train = data[data.season < year]
    test = data[data.season == year].copy()
    for arm, extra in [('primary',[]),('total',['total_line']),('challenger',['total_line','matchup'])]:
        cols = base.INPUTS+ADJ+extra
        assert all(np.isfinite(f[cols]).all().all() for f in (train,test))
        model = base.make_pipeline(base.SimpleImputer(strategy='median'),base.StandardScaler(),Ridge(alpha=1000))
        model.fit(train[cols],train.actual_margin-train.spread_line)
        edge = np.clip(.25*model.predict(test[cols]),-2,2)
        assert (np.abs(edge)>1e-10).all()
        test[arm+'_side'] = np.where(edge>0,test.home_team,test.away_team)
        test[arm] = np.sign(edge)*np.sign(test.actual_margin-test.spread_line)
    return test


def record(s):
    return tuple(int((s==k).sum()) for k in (1,-1,0))


def run(team_file,features,schedule,pairs,finals,ledger):
    counts = pd.read_csv(team_file).set_index(['game_id','posteam','defteam'],verify_integrity=True)[COUNTS].sort_index()
    hist = frame('strength_games_snapshot.csv','strength_epa_features.csv',counts,2025)
    current = frame(schedule,features,counts,2026)
    assert current.query('season == 2026').week.max()==14
    rows = pd.concat([score(hist,y) for y in range(2021,2026)]+[score(current,2026)])
    assert rows.game_id.is_unique
    cols=['game_id','season','spread_line','actual_margin','matchup','primary_side','total_side','challenger_side','primary','total','challenger']
    rows[cols].to_csv('pass_mix_games.csv',index=False)
    for label,g in [('2021-25',rows[rows.season<2026]),*rows.groupby('season')]:
        changed = g[g.total_side!=g.challenger_side]
        w,l,_ = record(g.challenger)
        print(label,len(g),*[record(g[k]) for k in ('primary','total','challenger')], 'changed vs total',record(changed.challenger),
              'vs primary',record(g.loc[g.primary_side!=g.challenger_side,'challenger']),
              'Wilson',binomtest(w,w+l).proportion_ci(method='wilson'))
    live=pd.read_csv(pairs).merge(pd.read_csv(finals),on=['provider_event_id','home_team','away_team'],how='left',validate='one_to_one',suffixes=('','_final'))
    ledger=pd.read_csv(ledger)
    live=live.merge(ledger[['game_id','pick','open_spread','close_spread','open_grade','close_grade']],on='game_id',validate='one_to_one',how='outer',indicator=True)
    assert live._merge.eq('both').all()
    stamp=lambda c:pd.to_datetime(live[c],utc=True)
    assert ((stamp('captured_at_utc')<=stamp('forecast_created_at_utc'))&(stamp('forecast_created_at_utc')<stamp('kickoff_utc'))).all()
    print('pending',live.home_score.isna().sum())
    live=live.dropna(subset=['home_score','away_score']).copy()
    assert (stamp('forecast_created_at_utc')<stamp('kickoff_utc_final')).all()
    margin=live.home_score-live.away_score
    for k,col in [('primary','baseline_margin'),('total','predicted_home_margin')]:
        side=np.sign(live[col]+live.home_line)
        assert side.ne(0).all()
        live[k]=side*np.sign(margin+live.home_line)
        live[k+'_home']=side>0
    assert (np.where(live.primary_home,live.home_team,live.away_team)==live.pick).all()
    for k in ['open','close']:
        grade=np.sign(np.where(live.primary_home,margin,-margin)+live[k+'_spread'])
        assert ((grade.map({1:'W',-1:'L',0:'P'})==live[k+'_grade'])|grade.isna()).all()
        live[k]=grade
    for label,g in [('live',live),*live.groupby(live.game_id.str.split('_').str[1])]:
        print(label,len(g),*[record(g[k]) for k in ('primary','total','open','close')], 'changed total',record(g.loc[g.total_home!=g.primary_home,'total']))
if __name__=='__main__':
    run(*(sys.argv[1:] or DEFAULT))
