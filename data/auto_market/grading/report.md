# NFL prospective grading

Updated: 2026-12-24T16:50:33.646222+00:00

| Metric | Result |
|---|---:|
| Forecasts | 92 |
| Graded games | 76 |
| Pending | 16 |
| Hypothetical wins | 33 |
| Hypothetical losses | 40 |
| Pushes | 3 |
| No lean | 0 |
| Win rate excluding pushes | 45.21% |
| Sportsbook MAE | 9.0724 |
| Model MAE | 9.0835 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 45

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 22 | 22 | 1 | 0 |
| regular | 28 | 17 | 0 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 52. Average point advantage: +0.010.

Earlier last observations: 20 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 20, "NEAR_KICKOFF_PROXY": 52, "NO_LATER_SAME_BOOK_QUOTE": 4, "PENDING_KICKOFF": 16}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 88. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 74 | 33 | 38 | 3 | 46.48% | 9.0040 |
| epa | 74 | 36 | 35 | 3 | 50.70% | 8.9923 |

Matched same-book near-kickoff comparisons: 51. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 52 | 27–22–3 | 55.10% | 9.4270 |
| last_observed | 52 | 26–23–3 | 53.06% | 9.4227 |
| expected | 52 | 25–24–3 | 51.02% | 9.4255 |

Complete forecast triples: 57. Starter identity changes: 8. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
