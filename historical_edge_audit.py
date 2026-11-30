"""Annual walk-forward audit of the primary model. Run from the repository root."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq, minimize
from scipy.special import expit, logit, softmax
from sklearn.linear_model import Ridge

import market_model as base

EPA = ['adj_off_epa_diff', 'adj_def_epa_diff', 'adj_off_success_diff', 'adj_def_success_diff']


def implied(odds):
    if pd.isna(odds) or abs(odds) < 100 or odds % 1:
        return np.nan
    return 100 / (100 + odds) if odds > 0 else -odds / (100 - odds)


def run(schedule, features, out):
    games = base.read_games(schedule).merge(pd.read_csv(features), on='game_id', how='left', validate='one_to_one')
    games = games.dropna(subset=['actual_margin', 'spread_line']).copy()
    if not np.isfinite(games[EPA]).all().all():
        raise ValueError('Missing EPA inputs')
    cols = base.INPUTS + EPA
    games['residual'] = games.actual_margin - games.spread_line
    folds = []
    for season in sorted(games.loc[games.season >= 2020, 'season'].unique()):
        train = games[games.season < season]
        test = games[games.season == season].copy()
        model = base.make_pipeline(base.SimpleImputer(strategy='median'), base.StandardScaler(), Ridge(alpha=1000))
        model.fit(train[cols], train.residual)
        test['adjustment'] = np.clip(base.SHRINK * model.predict(test[cols]), -base.CAP, base.CAP)
        contributions = model[:-1].transform(test[cols]) * model[-1].coef_ * base.SHRINK
        test['largest_margin_input'] = np.array(cols)[np.abs(contributions).argmax(axis=1)]
        test['input_home_points'] = contributions[np.arange(len(test)), np.abs(contributions).argmax(axis=1)]
        margins = train.actual_margin.to_numpy()
        for idx, row in test.iterrows():
            line = row.spread_line
            weights = -0.5 * ((train.spread_line.to_numpy() - line) / 3)**2
            target = line + row.adjustment
            tilt = brentq(lambda k: softmax(weights + k*margins) @ margins - target, -2, 2)
            mass = softmax(weights + tilt*margins)
            test.at[idx, 'home_probability'] = mass[margins > line].sum() / mass[margins != line].sum()
        h = test.home_spread_odds.map(implied)
        a = test.away_spread_odds.map(implied)
        test['market'] = h / (h+a)
        test['gap'] = test.home_probability - test.market
        if folds:
            # Fit a single reliability slope from earlier out-of-fold forecasts only.
            prior = pd.concat(folds).dropna(subset=['market']).query('residual != 0')
            x = logit(prior.home_probability) - logit(prior.market)
            offset = logit(prior.market)
            y = prior.residual.gt(0).astype(float)
            def loss(v):
                eta = offset + v[0]*x
                return np.sum(np.logaddexp(0, eta) - y*eta) + .5*v[0]**2
            fit = minimize(loss, [0.], bounds=[(0, 1)])
            if not fit.success:
                raise RuntimeError(fit.message)
            test['reliability'] = fit.x[0]
            prob = expit(logit(test.market) + fit.x[0]*(logit(test.home_probability)-logit(test.market)))
            test['candidate_side'] = np.where(prob.isna() | (prob == .5), np.sign(test.adjustment), np.sign(prob-.5))
        folds.append(test)
    p = pd.concat(folds).query('season >= 2021').copy()
    p['primary_grade'] = np.sign(p.residual)*np.sign(p.adjustment)
    p['candidate_grade'] = np.sign(p.residual)*p.candidate_side
    p['edge_grade'] = np.sign(p.residual)*np.sign(p.gap)
    p['abs_gap'] = p.gap.abs()
    out.mkdir(exist_ok=True, parents=True)
    fields = ['game_id','season','spread_line','home_spread_odds','away_spread_odds','adjustment',
              'largest_margin_input','input_home_points','home_probability','market','gap','abs_gap',
              'away_score','home_score','primary_grade','edge_grade','candidate_side','candidate_grade','reliability']
    p[fields].to_csv(out/'games.csv', index=False)
    ranked = p.dropna(subset=['gap']).nlargest(20, 'abs_gap').copy()
    home = ranked.gap.gt(0)
    ranked['pick'] = np.where(home, ranked.home_team, ranked.away_team)
    ranked['pick_line'] = np.where(home, -ranked.spread_line, ranked.spread_line)
    ranked['model_cover_pct'] = 100*np.where(home, ranked.home_probability, 1-ranked.home_probability)
    ranked['market_cover_pct'] = 100*np.where(home, ranked.market, 1-ranked.market)
    ranked['edge_pp'] = 100*ranked.abs_gap
    ranked['grade'] = ranked.edge_grade.map({1:'W', -1:'L', 0:'P'})
    ranked[['game_id','pick','pick_line','model_cover_pct','market_cover_pct','edge_pp','grade',
            'away_score','home_score','adjustment','largest_margin_input','input_home_points',
            'home_spread_odds','away_spread_odds']].to_csv(out/'largest_20.csv', index=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--schedule', default='data/auto_market/snapshots/20261130T043236303041Z/schedule_raw.csv.gz')
    parser.add_argument('--features', default='data/auto_market/snapshots/20261130T043236303041Z/epa_features_asof.csv.gz')
    parser.add_argument('--out', type=Path, default=Path('historical_edge_results'))
    args = parser.parse_args()
    run(args.schedule, args.features, args.out)
