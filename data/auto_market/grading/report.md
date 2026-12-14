# NFL prospective grading

Updated: 2026-12-14T01:20:20.329947+00:00

| Metric | Result |
|---|---:|
| Forecasts | 63 |
| Graded games | 58 |
| Pending | 5 |
| Hypothetical wins | 22 |
| Hypothetical losses | 33 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 40.00% |
| Sportsbook MAE | 9.4052 |
| Model MAE | 9.4261 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 27

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 14 | 13 | 0 | 0 |
| regular | 19 | 8 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 40. Average point advantage: +0.163.

Earlier last observations: 15 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 15, "NEAR_KICKOFF_PROXY": 40, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 4}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 61. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 56 | 22 | 31 | 3 | 41.51% | 9.3334 |
| epa | 56 | 26 | 27 | 3 | 49.06% | 9.3259 |

Matched same-book near-kickoff comparisons: 39. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 34 | 17–14–3 | 54.84% | 10.2066 |
| last_observed | 34 | 15–16–3 | 48.39% | 10.1998 |
| expected | 34 | 15–16–3 | 48.39% | 10.2026 |

Complete forecast triples: 39. Starter identity changes: 6. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
