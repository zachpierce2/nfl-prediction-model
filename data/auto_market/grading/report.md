# NFL prospective grading

Updated: 2026-12-27T16:36:49.590495+00:00

| Metric | Result |
|---|---:|
| Forecasts | 95 |
| Graded games | 82 |
| Pending | 13 |
| Hypothetical wins | 37 |
| Hypothetical losses | 42 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 46.84% |
| Sportsbook MAE | 8.8110 |
| Model MAE | 8.8161 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 51

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 26 | 24 | 1 | 0 |
| regular | 33 | 18 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 53. Average point advantage: +0.028.

Earlier last observations: 23 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 23, "NEAR_KICKOFF_PROXY": 53, "NO_LATER_SAME_BOOK_QUOTE": 6, "PENDING_KICKOFF": 13}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 91. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 78 | 35 | 40 | 3 | 46.67% | 8.6554 |
| epa | 78 | 38 | 37 | 3 | 50.67% | 8.6433 |

Matched same-book near-kickoff comparisons: 52. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 56 | 29–24–3 | 54.72% | 8.9099 |
| last_observed | 56 | 28–25–3 | 52.83% | 8.9055 |
| expected | 56 | 27–26–3 | 50.94% | 8.9082 |

Complete forecast triples: 60. Starter identity changes: 9. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
