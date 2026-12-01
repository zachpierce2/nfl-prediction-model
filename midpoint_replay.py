"""Fixed equal-weight spread forecast. Run from the repository root."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
import market_model as base

root = Path('data/auto_market')
adjusted = ['adj_off_epa_diff','adj_def_epa_diff','adj_off_success_diff','adj_def_success_diff']
def replay(schedule, features, years):
    games = base.read_games(schedule).merge(pd.read_csv(features)[['game_id']+adjusted], on='game_id', validate='one_to_one')
    games = games.dropna(subset=['actual_margin','spread_line'])
    parts = []
    for year in years:
        train = games[games.season < year]
        test = games[games.season == year].copy()
        if year == 2026:
            test = test[test.week <= 12].copy()
        for name, extra in [('primary', []), ('total', ['total_line'])]:
            cols = base.INPUTS+adjusted+extra
            assert np.isfinite(train[cols]).all().all() and np.isfinite(test[cols]).all().all()
            model = base.make_pipeline(base.SimpleImputer(strategy='median'),base.StandardScaler(),Ridge(alpha=1000))
            model.fit(train[cols],train.actual_margin-train.spread_line)
            test[name] = test.spread_line + np.clip(.25*model.predict(test[cols]),-2,2)
        parts.append(test)
    return pd.concat(parts)

def evaluate(g):
    g = g.copy()
    g['midpoint'] = (g.primary+g.total)/2
    for arm in ['primary','total','midpoint']:
        edge = g[arm]-g.spread_line
        assert edge.abs().gt(1e-10).all()
        g[arm+'_side'] = np.where(edge>0,g.home_team,g.away_team)
        g[arm+'_grade'] = np.sign(edge)*np.sign(g.actual_margin-g.spread_line)
    return g

def run():
    hist = replay('strength_games_snapshot.csv','strength_epa_features.csv',range(2021,2026))
    paths = sys.argv[1:] or [root/'snapshots/20261201T170120673098Z/schedule_asof.csv.gz',
        root/'snapshots/20261201T020114366592Z/epa_features_asof.csv.gz',root/'total_shadow/pairs.csv',root/'grading/final_scores.csv']
    current = replay(*paths[:2],[2026])
    live = pd.read_csv(paths[2]).merge(pd.read_csv(paths[3]),on=['provider_event_id','home_team','away_team'],suffixes=('','_final'),validate='one_to_one')
    assert (pd.to_datetime(live.captured_at_utc,utc=True)<=pd.to_datetime(live.forecast_created_at_utc,utc=True)).all()
    assert (pd.to_datetime(live.forecast_created_at_utc,utc=True)<pd.to_datetime(live.kickoff_utc_final,utc=True)).all()
    live = live.assign(spread_line=-live.home_line,actual_margin=live.home_score-live.away_score,primary=live.baseline_margin,total=live.predicted_home_margin)
    output=[]
    for period,frame in [('2021-25',hist),('2026 replay',current),('saved pairs',live)]:
        g=evaluate(frame)
        def record(series): return tuple(int(series.eq(i).sum()) for i in [1,-1,0])
        print(period,len(g),[record(g[n+'_grade']) for n in ['primary','total','midpoint']])
        for n in ['primary','total']:
            changed=g[g.midpoint_side!=g[n+'_side']]
            print(n,len(changed),record(changed.midpoint_grade))
            if period=='saved pairs': print(changed[['game_id',n+'_side','midpoint_side','midpoint_grade']].to_string(index=False))
        if period=='2021-25':print(g.groupby('season').midpoint_grade.apply(record))
        g['period']=period
        output.append(g[['period','game_id','spread_line','actual_margin','primary','total','midpoint','primary_side','total_side','midpoint_side','primary_grade','total_grade','midpoint_grade']])
    df=pd.concat(output)
    df[(df.primary_side!=df.total_side)].to_csv('midpoint_changed_picks.csv',index=False)

if __name__=='__main__': run()
