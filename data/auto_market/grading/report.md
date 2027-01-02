# NFL prospective grading

Updated: 2027-01-02T16:34:05.488512+00:00

| Metric | Result |
|---|---:|
| Forecasts | 108 |
| Graded games | 93 |
| Pending | 15 |
| Hypothetical wins | 41 |
| Hypothetical losses | 48 |
| Pushes | 4 |
| No lean | 0 |
| Win rate excluding pushes | 46.07% |
| Sportsbook MAE | 8.7796 |
| Model MAE | 8.7844 |

Grades use the frozen forecast and recorded spread. Any nonzero adjustment counts as a hypothetical lean, however tiny. This is not an executed betting record. No profit or ROI is claimed.

Only provider-confirmed completed games are graded. Pending games are not losses. Scores are fetched daily with a three-day lookback; outages longer than that may leave missing results.

## DraftKings opening-line comparison

Matched finals: 62

| Forecast | Wins | Losses | Pushes | No lean |
|---|---:|---:|---:|---:|
| opening | 31 | 29 | 2 | 0 |
| regular | 35 | 26 | 1 | 0 |


## Line movement against later sportsbook prices

Near-kickoff comparisons (within 60 minutes): 54. Average point advantage: +0.037.

Earlier last observations: 33 (excluded from that average).

Positive means the saved pick had a better spread than the later same-book quote. Each CSV row shows the quote time and minutes before kickoff. Three-hour polling may miss the closing price. These are proxies, not certified closing lines; odds/juice are shown separately and are not included in point value.

Status counts: {"EARLY_LAST_OBSERVATION": 33, "NEAR_KICKOFF_PROXY": 54, "NO_LATER_SAME_BOOK_QUOTE": 6, "PENDING_KICKOFF": 15}

## Prospective core versus EPA (paired games only)

Paired pregame forecasts: 104. Historical predictions are not backfilled.

| Model | Graded | Wins | Losses | Pushes | ATS win rate | MAE |
|---|---:|---:|---:|---:|---:|---:|
| core | 89 | 39 | 46 | 4 | 45.88% | 8.6421 |
| epa | 89 | 41 | 44 | 4 | 48.24% | 8.6350 |

Matched same-book near-kickoff comparisons: 53. Separate line-value means are in epa_shadow/summary.json. These are point-spread proxies, not certified closing prices or profit.
# Starting QB comparison

All three models use the same games and sportsbook quotes.

| Model | Graded | W–L–P | ATS | MAE |
|---|---:|---|---:|---:|
| epa | 58 | 30–24–4 | 55.56% | 8.6158 |
| last_observed | 58 | 29–25–4 | 53.70% | 8.6113 |
| expected | 58 | 28–26–4 | 51.85% | 8.6139 |

Complete forecast triples: 62. Starter identity changes: 9. Expected forecasts missing a control: 0. Controls missing EPA: 0.

The changed-starter subgroup and pairwise disagreements are in summary.json; per-game IDs, picks, results and errors are in changed_picks.csv. A small early sample does not establish improvement.
