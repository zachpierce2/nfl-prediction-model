# NFL prospective grading

Updated: 2026-12-17T16:01:56.493019+00:00

| Metric | Result |
|---|---:|
| Forecasts | 76 |
| Graded games | 60 |
| Pending | 16 |
| Hypothetical wins | 24 |
| Hypothetical losses | 33 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 42.11% |
| Sportsbook MAE | 9.2917 |
| Model MAE | 9.3060 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 29

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 14 | 14 | 1 | 0 |
| regular | 21 | 8 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 40. Average point advantage: +0.163.

Earlier last observations: 16 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 16, "NEAR_KICKOFF_PROXY": 40, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 74. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 58 | 24 | 31 | 3 | 43.64% | 9.2123 |
| epa | 58 | 27 | 28 | 3 | 49.09% | 9.2045 |

Matched same-book near-kickoff comparisons: 39. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 36 | 18–15–3 | 54.55% | 9.9621 |
| last_observed | 36 | 16–17–3 | 48.48% | 9.9555 |
| expected | 36 | 16–17–3 | 48.48% | 9.9581 |

Complete forecast triples: 52. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
