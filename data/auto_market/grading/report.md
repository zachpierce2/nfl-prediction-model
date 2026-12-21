# NFL prospective grading

Updated: 2026-12-21T19:25:33.354311+00:00

| Metric | Result |
|---|---:|
| Forecasts | 91 |
| Graded games | 75 |
| Pending | 16 |
| Hypothetical wins | 32 |
| Hypothetical losses | 40 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 44.44% |
| Sportsbook MAE | 9.0133 |
| Model MAE | 9.0246 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 44

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 21 | 22 | 1 | 0 |
| regular | 28 | 16 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 51. Average point advantage: +0.010.

Earlier last observations: 20 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 20, "NEAR_KICKOFF_PROXY": 51, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 87. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 73 | 32 | 38 | 3 | 45.71% | 8.9425 |
| epa | 73 | 36 | 34 | 3 | 51.43% | 8.9305 |

Matched same-book near-kickoff comparisons: 50. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 51 | 27–21–3 | 56.25% | 9.3471 |
| last_observed | 51 | 25–23–3 | 52.08% | 9.3433 |
| expected | 51 | 24–24–3 | 50.00% | 9.3462 |

Complete forecast triples: 56. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
