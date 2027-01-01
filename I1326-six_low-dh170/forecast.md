# Forecasts of solution 6 below D = 4 (#1326), written before any run at D < 4

Start 2027-01-01 08:33 UTC; cap 16:33 UTC.

Period Delta (full period) of solution 6, from the quadratic through D = 4, 4.5, 5 (22.39172548, 19.0949455, 16.4794094), in D and in ln(D-2) averaged:

| D | forecast Delta | spread |
|---|---|---|
| 3.98 | 22.54 | +-0.02 |
| 3.95 | 22.77 | +-0.03 |
| 3.9 | 23.15 | +-0.06 |

Ends of the last pair (from the task): 3.946 +- 0.006 (60 %), below D = 4 (90 %); 3.65 to 3.75 turns in half a period there (60 %).
Rule forecasts: step to the end from solution 5 to 6 about 0.003-0.008 (steps 0.278, 0.130, 0.057, 0.014 shrink by ~0.45 to ~0.25 each), so the end of solution 6 near 3.946.
Cost: 20 pieces, ~60 CPU s per Newton step, ~1 GB; a solve 10-20 min on one thread; the six D plus second grids and moved starts about 3-4 hours on 7 threads.

## Written 2027-01-01 13:58 UTC, before the rules are scored (ends 3.46268 3.74047 3.87042 3.9272 for 1 to 4, 3.94036 for 5, ring net at 3.935 has a pair, at 3.9375 and 3.94 none)

Rules for the ends E_k of the last pair, each fitted to solutions 1..k-1 and forecasting E_k for k = 5 (from 1 to 4) and k = 6 (from 1 to 5):
the six forms of ring_map_fourth.py (k/n linear in k, D_inf - c/k^p for p = 1, 0.5, 2, steps s/k, steps s/k^2), a geometric tail D_inf - c r^k
(three constants, fitted to the last three ends used), and Delta sqrt(n) at the end linear in k (Delta of solution k at D from its solves).
Bar: a rule carries the ends when both forecasts are within 0.003 of the ends (larger than the quoted ends' spreads, smaller than the step 0.013 from 4 to 5).
A rule that misses either is refuted. Forecast before the numbers: every rule whose ends rise with k misses E6, since the bracket of E6 (3.935, 3.9375)
lies below E5 = 3.94036. So no rule survives (80 %).

## Scores (16:27 UTC)

- t5: end 3.946 ± 0.006: MISSED (3.93628). Below D 4: met. 3.65 to 3.75 turns: MISSED (3.9459).
- Mine: periods at 3.98, 3.95, 3.9 met (22.5440, 22.7760, 23.1724). End near 3.946 from shrinking steps: MISSED. No rule survives: met (0 of 9).
