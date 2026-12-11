"""Walk-forward independent football margins and market blends, using one archive.

Run with a repository snapshot directory containing schedule_asof.csv.gz and
epa_features_asof.csv.gz. Historical grading uses nflverse schedule lines.
For a pregame scenario add --game GAME_ID --home-spread SIGNED_BOOK_LINE.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import market_model as market

EPA = ['adj_off_epa_diff', 'adj_def_epa_diff', 'adj_off_success_diff', 'adj_def_success_diff']
FOOTBALL = [c for c in market.FEATURES if not c.startswith('qb_')] + EPA


def ridge_predict(train, games, columns, target):
    fit = make_pipeline(StandardScaler(), Ridge(alpha=market.ALPHA))
    fit.fit(train[columns], target)
    return fit.predict(games[columns])


def market_weight(history):
    # Least-squares convex blend on earlier out-of-sample predictions.
    gap = history.spread_line - history.football
    denominator = gap.dot(gap)
    if denominator == 0:
        return 0.55
    return float(np.clip(gap.dot(history.actual_margin - history.football) / denominator, 0, 1))


def projections(train, games, weight):
    result = games[['game_id', 'season', 'spread_line', 'actual_margin']].copy()
    result['football'] = ridge_predict(train, games, FOOTBALL, train.actual_margin)
    for name, w in [('fixed', 0.55), ('learned', weight)]:
        result[name] = (1 - w) * result.football + w * result.spread_line
    priced = train.dropna(subset=['spread_line'])
    correction = ridge_predict(priced, games, market.INPUTS + EPA,
                               priced.actual_margin - priced.spread_line)
    result['primary'] = result.spread_line + np.clip(0.25 * correction, -2, 2)
    result['market_weight'] = weight
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--game')
    parser.add_argument('--home-spread', type=float)
    parser.add_argument('--out', type=Path, help='Optional per-game historical results CSV')
    args = parser.parse_args()
    if bool(args.game) != (args.home_spread is not None):
        parser.error('--game and --home-spread must be supplied together')
    games = market.read_games(args.snapshot / 'schedule_asof.csv.gz')
    epa = pd.read_csv(args.snapshot / 'epa_features_asof.csv.gz')
    games = games.merge(epa, on='game_id', how='left', validate='one_to_one')
    played = games.dropna(subset=['actual_margin'])
    if played[FOOTBALL].isna().any().any():
        raise ValueError('Missing historical football inputs')
    folds = []
    for season in sorted(played.season.unique()):
        if season < 2020:
            continue
        train = played[played.season < season]
        test = played[played.season.eq(season)].dropna(subset=['spread_line'])
        if test.empty:
            continue
        weight = market_weight(pd.concat(folds)) if folds else 0.55
        folds.append(projections(train, test, weight))
    history = pd.concat(folds, ignore_index=True)
    if args.out:
        history.to_csv(args.out, index=False)
    # Exclude the newest season (potentially incomplete) and first calibration fold.
    evaluated = history[history.season.between(2021, games.season.max() - 1)]
    for name in ['spread_line', 'football', 'fixed', 'learned', 'primary']:
        edge = evaluated[name] - evaluated.spread_line
        picked = edge.abs() > 1e-10
        cover = (np.sign(edge) * (evaluated.actual_margin - evaluated.spread_line))[picked]
        print(name, 'W-L-P', int((cover > 0).sum()), int((cover < 0).sum()),
              int((cover == 0).sum()), 'passes', int((~picked).sum()),
              'MAE', round((evaluated[name] - evaluated.actual_margin).abs().mean(), 3))
    if args.game:
        game = games.loc[games.game_id.eq(args.game)].copy()
        if len(game) != 1 or game.actual_margin.notna().any():
            parser.error('Select a game unplayed at the snapshot')
        season = game.season.iloc[0]
        game['spread_line'] = -args.home_spread
        result = projections(played[played.season < season], game,
                             market_weight(history[history.season < season]))
        print(result.to_string(index=False))


if __name__ == '__main__':
    main()
