"""Annual paired ATS replay. Run from repository root with python defensive_workload.py."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge

import market_model as base

ADJUSTED = ['adj_off_epa_diff', 'adj_def_epa_diff', 'adj_off_success_diff', 'adj_def_success_diff']
SNAPSHOTS = Path('data/auto_market/snapshots')
OUT = Path('defensive_workload_results')


def assemble(schedule, features, plays):
    games = base.read_games(schedule)
    games = games.merge(pd.read_csv(features)[['game_id'] + ADJUSTED], on='game_id',
                        how='left', validate='one_to_one')
    plays = plays.set_index(['game_id', 'defteam'], verify_integrity=True).plays
    workload = {}
    for _, season in games.groupby('season'):
        prior = {}
        for day, slate in season.groupby('gameday', sort=True):
            def excess(team):
                if team not in prior:
                    return 0
                last_day, count = prior[team]
                return count - 60 if (day-last_day).days <= 7 else 0
            for game in slate.itertuples():
                workload[game.game_id] = excess(game.home_team) - excess(game.away_team)
            for game in slate.dropna(subset=['actual_margin']).itertuples():
                for team in (game.home_team, game.away_team):
                    prior[team] = (day, plays.get((game.game_id, team), np.nan))
    games['workload'] = games.game_id.map(workload)
    return games.dropna(subset=['actual_margin','spread_line'])


def replay(frame, year):
    cols = base.INPUTS + ADJUSTED + ['total_line']
    train = frame[frame.season < year]
    test = frame[frame.season == year].copy()
    for data in (train, test):
        assert np.isfinite(data[cols + ['workload']]).all().all()
    rows = test[['game_id','season','week','spread_line','actual_margin','workload']].copy()
    for name, inputs in [('incumbent', cols), ('challenger', cols + ['workload'])]:
        model = base.make_pipeline(base.SimpleImputer(strategy='median'), base.StandardScaler(), Ridge(alpha=1000))
        model.fit(train[inputs], train.actual_margin-train.spread_line)
        adjustment = np.clip(0.25 * model.predict(test[inputs]), -2, 2)
        assert (np.abs(adjustment) > 1e-10).all()
        rows[name+'_adjustment'] = adjustment
        rows[name] = np.sign(adjustment) * np.sign(test.actual_margin - test.spread_line)
    rows['changed'] = np.sign(rows.incumbent_adjustment) != np.sign(rows.challenger_adjustment)
    return rows


def run(schedule, features, current_teams):
    past_teams = pd.read_csv('carryover_team_game_epa.csv')
    historic = assemble('strength_games_snapshot.csv', 'strength_epa_features.csv', past_teams)
    recent_teams = pd.read_csv(current_teams, usecols=['game_id','defteam','plays'])
    current = assemble(schedule, features, pd.concat([past_teams, recent_teams]))
    frames = [replay(historic, year) for year in range(2021, 2026)]
    frames.append(replay(current[(current.season < 2026) | (current.week <= 12)], 2026))
    results = pd.concat(frames)
    assert results.game_id.is_unique
    OUT.mkdir(exist_ok=True)
    results.to_csv(OUT/'games.csv', index=False)
    for label, g in [('2021-25',results[results.season<2026]), *results.groupby('season')]:
        record = lambda s: tuple(int(s.eq(k).sum()) for k in (1,-1,0))
        print(label, record(g.incumbent), record(g.challenger), record(g[g.changed].challenger))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--schedule', default=SNAPSHOTS/'20261201T170120673098Z/schedule_asof.csv.gz')
    parser.add_argument('--features', default=SNAPSHOTS/'20261201T020114366592Z/epa_features_asof.csv.gz')
    parser.add_argument('--teams', default=SNAPSHOTS/'20261201T020114366592Z/epa_team_games_asof.csv.gz')
    args = parser.parse_args()
    run(args.schedule, args.features, args.teams)
