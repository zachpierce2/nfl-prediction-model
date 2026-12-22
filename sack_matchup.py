"""Run python sack_matchup.py from the research branch root."""
from collections import defaultdict, deque
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.linear_model import Ridge
import market_model as base

ROOT = Path('data/auto_market')
SNAP = ROOT/'snapshots/20261222T101401734936Z'
DEFAULT = [SNAP/'advanced/team_aggregates_asof.csv.gz', SNAP/'epa_features_asof.csv.gz',
           SNAP/'schedule_asof.csv.gz', ROOT/'total_shadow/pairs.csv',ROOT/'grading/final_scores.csv',
           ROOT/'primary/weekly_ats_ledger.csv']
EPA = ['adj_off_epa_diff','adj_def_epa_diff','adj_off_success_diff','adj_def_success_diff']
FOOT = [c for c in base.FEATURES if not c.startswith('qb_')] + EPA


def sack_rate(history):
    return (7 + sum(v[0] for v in history))/(100 + sum(v[1] for v in history))


def frame(schedule, features, counts, last):
    games = base.read_games(schedule).dropna(subset=['actual_margin'])
    games = games[games.season <= last].merge(pd.read_csv(features)[['game_id']+EPA],how='left',validate='one_to_one')
    for _, season in games.groupby('season'):
        offense = defaultdict(lambda: deque(maxlen=4))
        defense = defaultdict(lambda: deque(maxlen=4))
        for _, slate in season.groupby('gameday',sort=True):
            for game in slate.itertuples():
                h,a = game.home_team,game.away_team
                games.loc[game.Index,'sack_matchup'] = (sack_rate(offense[a])*sack_rate(defense[h])
                                                       -sack_rate(offense[h])*sack_rate(defense[a]))/.07
            for game in slate.itertuples():
                for team,opp in [(game.home_team,game.away_team),(game.away_team,game.home_team)]:
                    pair=counts[(game.game_id,team,opp)]
                    offense[team].append(pair)
                    defense[opp].append(pair)
    return games


def fold(data,year):
    train=data[data.season<year]
    test=data[data.season==year].dropna(subset=['spread_line']).copy()
    for arm,cols in [('football',FOOT),('sacks',FOOT+['sack_matchup']),
                     ('primary',base.INPUTS+EPA),('total',base.INPUTS+EPA+['total_line'])]:
        market=arm in ('primary','total')
        earlier=train.dropna(subset=['spread_line']) if market else train
        assert all(np.isfinite(d[cols]).all().all() for d in (earlier,test))
        fit=base.make_pipeline(base.StandardScaler(),Ridge(alpha=1000))
        target=earlier.actual_margin-earlier.spread_line if market else earlier.actual_margin
        fit.fit(earlier[cols],target)
        pred=fit.predict(test[cols])
        test[arm]=test.spread_line+np.clip(.25*pred,-2,2) if market else pred
    return test


def record(grades):
    return tuple(int((grades==i).sum()) for i in (1,-1,0))


def run(team_file,features,schedule,pairs,finals,ledger):
    team=pd.read_csv(team_file)
    assert not team.duplicated(['game_id','posteam','defteam']).any()
    assert (team[['sacks','dropbacks']]>=0).all().all() and team.sacks.le(team.dropbacks).all()
    counts={(r.game_id,r.posteam,r.defteam):(r.sacks,r.dropbacks) for r in team.itertuples()}
    hist=frame('strength_games_snapshot.csv','strength_epa_features.csv',counts,2025)
    current=frame(schedule,features,counts,2026)
    assert current.query('season==2026').week.max()==15
    rows=pd.concat([fold(hist,y) for y in range(2021,2026)]+[fold(current,2026)])
    assert rows.game_id.is_unique
    arms=['football','sacks','primary','total']
    rows[['game_id','spread_line','actual_margin','sack_matchup']+arms].to_csv('sack_matchup_games.csv',index=False)
    for label,g in [('2021-25',rows[rows.season<2026]),*rows.groupby('season')]:
        side=np.sign(g[arms].sub(g.spread_line,axis=0))
        assert side.ne(0).all().all()
        grades=side.mul(np.sign(g.actual_margin-g.spread_line),axis=0)
        changed=side.sacks!=side.football
        w,l,_=record(grades.sacks)
        print(label,len(g),[record(grades[a]) for a in arms],'MAE',g[arms].sub(g.actual_margin,axis=0).abs().mean().round(5).tolist(),
              'changed vs football',record(grades.sacks[changed]),'vs primary',record(grades.sacks[side.primary!=side.sacks]),
              'Wilson',binomtest(w,w+l).proportion_ci(method='wilson'))
    live=pd.read_csv(pairs).merge(pd.read_csv(finals),on=['provider_event_id','home_team','away_team'],how='left',validate='one_to_one',suffixes=('','_final'))
    book=pd.read_csv(ledger).dropna(subset=['pick'])
    live=live.merge(book[['game_id','pick','open_spread','close_spread','open_grade','close_grade']],on='game_id',validate='one_to_one',how='outer',indicator=True)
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
        assert grade.map({1:'W',-1:'L',0:'P'}).eq(live[k+'_grade']).all()
        live[k]=grade
    for label,g in [('live',live),*live.groupby(live.game_id.str.split('_').str[1])]:
        print(label,len(g),*[record(g[k]) for k in ('primary','total','open','close')], 'changed total',record(g.loc[g.total_home!=g.primary_home,'total']))
if __name__=='__main__':
    run(*(sys.argv[1:] or DEFAULT))
