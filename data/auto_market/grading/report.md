# NFL prospective grading

Updated: 2026-12-25T16:50:20.951341+00:00

| Metric | Result |
|---|---:|
| Forecasts | 93 |
| Graded games | 77 |
| Pending | 16 |
| Hypothetical wins | 33 |
| Hypothetical losses | 41 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 44.59% |
| Sportsbook MAE | 8.9870 |
| Model MAE | 8.9986 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 46

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 22 | 23 | 1 | 0 |
| regular | 29 | 17 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 52. Average point advantage: +0.010.

Earlier last observations: 21 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 21, "NEAR_KICKOFF_PROXY": 52, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 89. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 75 | 33 | 39 | 3 | 45.83% | 8.9179 |
| epa | 75 | 36 | 36 | 3 | 50.00% | 8.9071 |

Matched same-book near-kickoff comparisons: 51. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 53 | 27–23–3 | 54.00% | 9.2982 |
| last_observed | 53 | 26–24–3 | 52.00% | 9.2934 |
| expected | 53 | 25–25–3 | 50.00% | 9.2962 |

Complete forecast triples: 58. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
