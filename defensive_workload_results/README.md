# Defensive workload experiment, December 1, 2026

Base snapshot c669ca3e1756d67f554e41f0c33adf78586c7548. Run `python defensive_workload.py` from the repository root. A team's exposure is its previous same-season defensive run/pass play count minus 60 if that game was 1–7 calendar days earlier, otherwise zero. The candidate adds home exposure minus away exposure to the spread + opponent-adjusted EPA/success + total regression. All other inputs and constants are fixed. Each season trains on completed earlier seasons from 2017 onward. Historical schedule spreads lack verified capture times. The 2026 replay uses archived inputs and is retrospective.

| Period | Games | Benchmark W-L-P | Candidate W-L-P | Candidate on changed picks |
|---|---:|---|---|---|
| 2021–2025 | 1424 | 725-666-33 | 710-681-33 | 31-46-0 |
| 2026 through Week 12 | 179 | 86-86-7 | 87-85-7 | 4-3-0 |

Live check: joined unique total-shadow pairs to provider finals by event ID and both teams, verified quote capture <= forecast creation < provider kickoff, and graded final home margin plus archived home handicap from each chosen side. Of 43 pairs, 29 finalized. Week 12 primary 9-4-3, with total 6-7-3. Cumulative primary 17-9-3, with total 14-12-3. This workload candidate has no prospective record. No promotion.
