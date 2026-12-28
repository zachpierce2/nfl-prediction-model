# NFL prospective grading

Updated: 2026-12-28T20:18:31.339111+00:00

| Metric | Result |
|---|---:|
| Forecasts | 107 |
| Graded games | 91 |
| Pending | 16 |
| Hypothetical wins | 40 |
| Hypothetical losses | 48 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 45.45% |
| Sportsbook MAE | 8.9615 |
| Model MAE | 8.9672 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 60

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 30 | 29 | 1 | 0 |
| regular | 34 | 25 | 1 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 54. Average point advantage: +0.037.

Earlier last observations: 31 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 31, "NEAR_KICKOFF_PROXY": 54, "NO_LATER_SAME_BOOK_QUOTE": 6, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 103. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 87 | 38 | 46 | 3 | 45.24% | 8.8300 |
| epa | 87 | 40 | 44 | 3 | 47.62% | 8.8247 |

Matched same-book near-kickoff comparisons: 53. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 56 | 29–24–3 | 54.72% | 8.9099 |
| last_observed | 56 | 28–25–3 | 52.83% | 8.9055 |
| expected | 56 | 27–26–3 | 50.94% | 8.9082 |

Complete forecast triples: 61. Starter identity changes: 9. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
