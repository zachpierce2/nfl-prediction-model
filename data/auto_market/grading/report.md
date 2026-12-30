# NFL prospective grading

Updated: 2026-12-30T17:16:57.957876+00:00

| Metric | Result |
|---|---:|
| Forecasts | 108 |
| Graded games | 92 |
| Pending | 16 |
| Hypothetical wins | 41 |
| Hypothetical losses | 48 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 46.07% |
| Sportsbook MAE | 8.8750 |
| Model MAE | 8.8791 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 61

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 31 | 29 | 1 | 0 |
| regular | 35 | 25 | 1 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 54. Average point advantage: +0.037.

Earlier last observations: 32 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 32, "NEAR_KICKOFF_PROXY": 54, "NO_LATER_SAME_BOOK_QUOTE": 6, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 104. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 88 | 39 | 46 | 3 | 45.88% | 8.7394 |
| epa | 88 | 41 | 44 | 3 | 48.24% | 8.7331 |

Matched same-book near-kickoff comparisons: 53. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 57 | 30–24–3 | 55.56% | 8.7669 |
| last_observed | 57 | 29–25–3 | 53.70% | 8.7619 |
| expected | 57 | 28–26–3 | 51.85% | 8.7645 |

Complete forecast triples: 62. Starter identity changes: 9. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
