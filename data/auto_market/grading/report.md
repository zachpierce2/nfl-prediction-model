# NFL prospective grading

Updated: 2026-12-04T10:36:50.164596+00:00

| Metric | Result |
|---|---:|
| Forecasts | 46 |
| Graded games | 32 |
| Pending | 14 |
| Hypothetical wins | 15 |
| Hypothetical losses | 14 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 51.72% |
| Sportsbook MAE | 8.1875 |
| Model MAE | 8.1752 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 1

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 1 | 0 | 0 | 0 |
| regular | 0 | 1 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 27. Average point advantage: +0.222.

Earlier last observations: 1 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 1, "NEAR_KICKOFF_PROXY": 27, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 14}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 44. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 30 | 15 | 12 | 3 | 55.56% | 7.9186 |
| epa | 30 | 18 | 9 | 3 | 66.67% | 7.9168 |

Matched same-book near-kickoff comparisons: 26. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 20 | 12–5–3 | 70.59% | 8.7648 |
| last_observed | 20 | 11–6–3 | 64.71% | 8.7643 |
| expected | 20 | 11–6–3 | 64.71% | 8.7665 |

Complete forecast triples: 22. Starter identity changes: 3. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
