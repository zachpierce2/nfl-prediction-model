# NFL prospective grading

Updated: 2026-11-30T06:23:43.919422+00:00

| Metric | Result |
|---|---:|
| Forecasts | 44 |
| Graded games | 30 |
| Pending | 14 |
| Hypothetical wins | 14 |
| Hypothetical losses | 13 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 51.85% |
| Sportsbook MAE | 7.7500 |
| Model MAE | 7.7368 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 0

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 0 | 0 | 0 | 0 |
| regular | 0 | 0 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 26. Average point advantage: +0.212.

Earlier last observations: 0 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"NEAR_KICKOFF_PROXY": 26, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 14}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 42. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 28 | 14 | 11 | 3 | 56.00% | 7.4306 |
| epa | 28 | 17 | 8 | 3 | 68.00% | 7.4300 |

Matched same-book near-kickoff comparisons: 25. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 18 | 11–4–3 | 73.33% | 8.1018 |
| last_observed | 18 | 10–5–3 | 66.67% | 8.0996 |
| expected | 18 | 10–5–3 | 66.67% | 8.1021 |

Complete forecast triples: 20. Starter identity changes: 3. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
