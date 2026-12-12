# NFL prospective grading

Updated: 2026-12-12T02:50:08.740589+00:00

| Metric | Result |
|---|---:|
| Forecasts | 61 |
| Graded games | 46 |
| Pending | 15 |
| Hypothetical wins | 19 |
| Hypothetical losses | 24 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 44.19% |
| Sportsbook MAE | 8.6739 |
| Model MAE | 8.6803 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 15

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 7 | 8 | 0 | 0 |
| regular | 11 | 4 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 39. Average point advantage: +0.154.

Earlier last observations: 3 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 3, "NEAR_KICKOFF_PROXY": 39, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 15}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 59. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 44 | 19 | 22 | 3 | 46.34% | 8.5283 |
| epa | 44 | 21 | 20 | 3 | 51.22% | 8.5282 |

Matched same-book near-kickoff comparisons: 38. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 22 | 12–7–3 | 63.16% | 9.0916 |
| last_observed | 22 | 11–8–3 | 57.89% | 9.0876 |
| expected | 22 | 11–8–3 | 57.89% | 9.0897 |

Complete forecast triples: 37. Starter identity changes: 6. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
