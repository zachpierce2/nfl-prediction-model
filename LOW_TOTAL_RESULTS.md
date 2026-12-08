# Low-total model selection, December 8, 2026

Frozen rule: below the median sportsbook total of completed prior seasons (2017 onward), pick the spread + EPA + total model; at or above it, pick spread + EPA. Use the same spread for both. The hypothesis is that fewer expected points affect how efficiently team strength translates to point margin. No cutoff search. Annual prior-season-only ridge fits, alpha 1000, quarter-strength residual capped at two points. Run python low_total_replay.py from the repository root. The base snapshot is e3b52ddcae803875a922a12fedcb8554bae88e42.

| Sample | Primary W-L-P | With total | Challenger | Challenger on switches vs primary | Challenger on switches vs with total |
|---|---|---|---|---|---|
| 2021–25 (1424) | 714–677–33 | 725–666–33 | 718–673–33 | 46–42–3 | 14–21–0 |
| 2026 through W13 (193) | 99–87–7 | 96–90–7 | 97–89–7 | 10–12–1 | 4–3–0 |
| Past timestamped pairs (43) | 21–19–3 | 21–19–3 | 22–18–3 | 3–2–0 | 2–1–0 |

The last row reconstructs the challenger after final scores. These games overlap the 2026 replay. The two underlying models have prospective forecasts. The archived schedule lines for the historical replay lack verified capture times. The companion CSV contains every disagreement in each sample; agreements produce the same side for all three arms. No production change.
