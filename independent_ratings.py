"""Independent opponent-adjusted football forecasts and chronological evaluation.

Run: python independent_ratings.py SNAPSHOT [--game GAME_ID]
All training features are football-only. The schedule spread is used for grading.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import market_model as market
from football_market_blend import EPA, FOOTBALL, ridge_predict

# Development choices: score update rates and fraction carried into the next year.
SETTINGS = [(rate, carry) for rate in (0.06, 0.12, 0.20) for carry in (0.35, 0.70)]
RATINGS = ['rated_offense_diff', 'rated_defense_diff']


def rated_features(games, rate, carry):
    offense, defense = {}, {}
    rows = []
    previous_season = None
    schedule = games[['gameday', 'season', 'home_team', 'away_team', 'actual_margin',
                      'home_field', 'home_score', 'away_score']]
    for (_, season), day in schedule.groupby(['gameday', 'season'], sort=True):
        if previous_season != season:
            for ratings in (offense, defense):
                for team in ratings:
                    ratings[team] *= carry
            previous_season = season
        updates = []
        for game in day.itertuples():
            home, away = game.home_team, game.away_team
            ho, ao = offense.get(home, 0.), offense.get(away, 0.)
            hd, ad = defense.get(home, 0.), defense.get(away, 0.)
            rows.append((game.Index, ho - ao, hd - ad))
            if pd.isna(game.actual_margin):
                continue
            # Split scoring surprises between the offense and opposing defense.
            field = game.home_field
            home_error = game.home_score - (22 + field + ho - ad)
            away_error = game.away_score - (22 - field + ao - hd)
            updates.append((home, away, rate * home_error, rate * away_error))
        for home, away, home_delta, away_delta in updates:
            offense[home] = offense.get(home, 0.) + home_delta
            defense[away] = defense.get(away, 0.) - home_delta
            offense[away] = offense.get(away, 0.) + away_delta
            defense[home] = defense.get(home, 0.) - away_delta
    return pd.DataFrame(rows, columns=['index', *RATINGS]).set_index('index')


def predict_folds(frame, columns):
    forecasts = pd.Series(np.nan, index=frame.index)
    for season in sorted(frame.season.unique()):
        if season < 2021:
            continue
        train = frame[(frame.season < season) & frame.actual_margin.notna()]
        test = frame[frame.season == season]
        forecasts.loc[test.index] = ridge_predict(train, test, columns, train.actual_margin)
    return forecasts


def report(name, rows, predictions):
    margin = rows.actual_margin
    edge = predictions.loc[rows.index] - rows.spread_line
    outcome = np.sign(edge) * (margin - rows.spread_line)
    active = edge.abs() > 1e-10
    print(name, 'games', len(rows), 'W-L-P', (outcome[active] > 0).sum(),
          (outcome[active] < 0).sum(), (outcome[active] == 0).sum(),
          'MAE', round((predictions.loc[rows.index] - margin).abs().mean(), 4))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--game')
    args = parser.parse_args()
    games = market.read_games(args.snapshot / 'schedule_asof.csv.gz')
    epa = pd.read_csv(args.snapshot / 'epa_features_asof.csv.gz')
    games = games.merge(epa, on='game_id', how='left', validate='one_to_one')
    # Forecast only rows with archived inputs. Never silently drop a graded game.
    if games.loc[games.actual_margin.notna(), EPA].isna().any().any():
        raise ValueError('Missing historical EPA')
    baseline = predict_folds(games, FOOTBALL)
    dev = games.season.between(2021, 2023) & games.actual_margin.notna()
    candidates = {}
    for rate, carry in SETTINGS:
        frame = games.join(rated_features(games, rate, carry))
        # Fit the score margin directly; never train on ATS outcomes or odds.
        pred = predict_folds(frame, FOOTBALL + RATINGS)
        error = (pred[dev] - games.loc[dev, 'actual_margin']).abs().mean()
        candidates[(rate, carry)] = (error, pred)
    settings = min(candidates, key=lambda key: candidates[key][0])
    print('Chosen by 2021-23 margin MAE:', settings)
    candidate = candidates[settings][1]
    graded = games.dropna(subset=['actual_margin', 'spread_line'])
    for start, end in [(2021, 2023), (2024, 2024), (2025, 2025), (2024, 2025), (2021, 2025), (2026, 2026)]:
        rows = graded[graded.season.between(start, end)]
        print(start, end)
        report('baseline', rows, baseline)
        report('candidate', rows, candidate)
    if args.game:
        game = games.loc[games.game_id == args.game]
        if len(game) != 1 or game.actual_margin.notna().any():
            parser.error('Select an unplayed game in the archive')
        print('Home margin, baseline and candidate:', baseline[game.index].iloc[0],
              candidate[game.index].iloc[0])


if __name__ == '__main__':
    main()
