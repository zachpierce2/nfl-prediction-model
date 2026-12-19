# NFL prospective grading

Updated: 2026-12-19T15:09:59.429848+00:00

| Metric | Result |
|---|---:|
| Forecasts | 80 |
| Graded games | 61 |
| Pending | 19 |
| Hypothetical wins | 24 |
| Hypothetical losses | 34 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 41.38% |
| Sportsbook MAE | 9.1967 |
| Model MAE | 9.2143 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 30

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 14 | 15 | 1 | 0 |
| regular | 21 | 9 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 41. Average point advantage: +0.061.

Earlier last observations: 16 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 16, "NEAR_KICKOFF_PROXY": 41, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 19}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 78. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 59 | 24 | 32 | 3 | 42.86% | 9.1190 |
| epa | 59 | 27 | 29 | 3 | 48.21% | 9.1128 |

Matched same-book near-kickoff comparisons: 40. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 37 | 18–16–3 | 52.94% | 9.7954 |
| last_observed | 37 | 16–18–3 | 47.06% | 9.7893 |
| expected | 37 | 16–18–3 | 47.06% | 9.7918 |

Complete forecast triples: 56. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
