# NFL prospective grading

Updated: 2026-12-08T10:38:05.591271+00:00

| Metric | Result |
|---|---:|
| Forecasts | 60 |
| Graded games | 45 |
| Pending | 15 |
| Hypothetical wins | 19 |
| Hypothetical losses | 23 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 45.24% |
| Sportsbook MAE | 8.7556 |
| Model MAE | 8.7606 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 14

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 6 | 8 | 0 | 0 |
| regular | 10 | 4 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 39. Average point advantage: +0.154.

Earlier last observations: 2 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 2, "NEAR_KICKOFF_PROXY": 39, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 15}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 58. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 43 | 19 | 21 | 3 | 47.50% | 8.6088 |
| epa | 43 | 21 | 19 | 3 | 52.50% | 8.6091 |

Matched same-book near-kickoff comparisons: 38. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 21 | 12–6–3 | 66.67% | 9.2841 |
| last_observed | 21 | 11–7–3 | 61.11% | 9.2823 |
| expected | 21 | 11–7–3 | 61.11% | 9.2844 |

Complete forecast triples: 36. Starter identity changes: 6. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
