# NFL prospective grading

Updated: 2026-12-20T15:26:28.113256+00:00

| Metric | Result |
|---|---:|
| Forecasts | 82 |
| Graded games | 63 |
| Pending | 19 |
| Hypothetical wins | 25 |
| Hypothetical losses | 35 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 41.67% |
| Sportsbook MAE | 8.9921 |
| Model MAE | 9.0077 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 32

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 15 | 16 | 1 | 0 |
| regular | 22 | 10 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 42. Average point advantage: +0.167.

Earlier last observations: 17 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 17, "NEAR_KICKOFF_PROXY": 42, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 19}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 78. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 61 | 25 | 33 | 3 | 43.10% | 8.9088 |
| epa | 61 | 28 | 30 | 3 | 48.28% | 8.9009 |

Matched same-book near-kickoff comparisons: 41. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 39 | 19–17–3 | 52.78% | 9.4289 |
| last_observed | 39 | 17–19–3 | 47.22% | 9.4229 |
| expected | 39 | 17–19–3 | 47.22% | 9.4253 |

Complete forecast triples: 56. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
