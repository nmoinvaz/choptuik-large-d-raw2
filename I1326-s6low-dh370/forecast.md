## Solution 6 at D 7 to 5, from the stored points (written 2026-12-31 14:17 UTC, before any solve; fc/fc.py, output fc/fc.txt)
Rule A: the polynomial in 1/(D-2) through the 5 stored solution-6 points nearest in that variable.
Rule B: solution 5's period times the ratio solution 6 / solution 5, that ratio a polynomial in 1/(D-2) through the 5 nearest D stored for both (solution 5 below D 6 is itself a polynomial extrapolation).

| D | rule A | rule B |
|---|---|---|
| 7 | 9.6539 | 9.6529 |
| 6.5 | 10.8553 | 10.8493 |
| 6 | 12.3937 | 12.3588 |
| 5.5 | 14.3867 | 14.1898 |
| 5 | 16.9407 | 15.9285 |

The rules agree to 1e-3 at D 7 and 6.5 and part at D 5 by 1.0. I expect A to be high below D 6 (the extrapolation runs far from the data, 7.4 to 5), so my range at D 6 is 12.30 to 12.40 and at D 5 15.5 to 17.0.

## Milestone: D 7.4, 8 and 8.25 on 96 points (written 2026-12-31 14:17 UTC, before the first solve)
- D 7.6 has no state in either raw repository, so D 8.25 stands in for it (the D 8 start is the macbook layout, 1.6e-8 from the stored period; the stored D 8 state of win2 is not in a raw repository).
- Settings --fast=1 --kc=192 --ks=240 --weak=224 --noise=1e-12,1e-16,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --full=1, 3 threads.
- Each solves in 20 to 60 min and peaks under 5 GB, Delta within 1e-6 of the stored period (8.874014998613, 7.927955356294, 7.595979264851); constraint below 1e-8.
- D 7.4 solve started 14:19 UTC, 3 threads
- D 8 (3 threads) and D 8.25 (2 threads) started 14:29 UTC; the D 7.4 first Jacobian took 316 s, peak so far 0.36 GB

## Round r2: starts that do not matter (written 2026-12-31 16:37 UTC; round r1 above is void for the 1e-19 end: D 7.4 solved at 8.874014998773 with rows error 1.1e-6)
- Per t5: end with noise 1e-24 and 1e-26, --tol=1e-9 --pass=1e-9. Stage a to 1e-19 (pass and tol 3e-5), stage b 1e-19 to 1e-26 (--curve=1e-14).
- D 7.4 from start A (log-grid state, 3e-11 from stored) and start B (mu x (1+5.9e-6): Delta +1.0e-5, max|F| 1.2e-5): both 3 threads, stage a 20 to 50 min, stage b 30 to 90 min, peak under 3 GB each.
- The two Deltas meet within 1e-7 of each other and of the stored 8.874014998613 within 1e-6; rows error below 3e-7. If not, report the smallest sigma and both residuals to t5 before any walk.
- D 8 from its start (2 threads): 1.5 to 3 h.

## D 7.2, 7.0 and 6.8 (written 2026-12-31 22:45 UTC, before their solves; fc/fc2.py, output fc/fc2.txt)
Rule: solution 5's period at the same D times the ratio solution 6 / solution 5, the ratio a polynomial in ln(D-2) through the 5 nearest D (it goes 1.160 at D 7.4 to 1.138 at D 9.1, smoothly). Solution 5's period at 7.2 is interpolated in ln(D-2).

| D | forecast | spread over 4, 5, 6 points |
|---|---|---|
| 7.2 | 9.2467 | 2e-4 |
| 7 | 9.6524 | 1.9e-3 |
| 6.8 | 10.0961 | 7.1e-3 |

- Predicted starts from eight log-grid states (D 7.4, 8, 8.25, 8.5, 8.8, 9.1, 9.4, 9.7) in ln(D-2): max |F| below 3e-5 at 7.2; I expect a refusal or 1e-4 at 6.8.
- Each solve (stage a, 3 threads): 1.5 to 2.5 h, peak 2 GB, the last exact Newton step moves the period by under 1e-7.
- Periods within 3e-3 of the forecast at 7.2 and 7, 1e-2 at 6.8.

## D 7.2 from two starts (written 2026-12-31 22:50 UTC, before the solves)
- Start A: ln(D-2) through 8 log-grid states (7.4 to 9.7), no taper: max|F| 3.5e-5, constraint 1.4e-5, Delta 9.246592. Start B: 1/D, taper 12, same states: max|F| 2.1e-5, Delta 9.246597. The ln start is a little above the 3e-5 of solution 5's rule; both are run.
- Forecast of the ratio rule 9.2467; the two starts say 9.24659. Solves: 1.8 to 2.5 h each, 3 threads each, 2 GB, ending SOLVED with the two Deltas within 1e-7 and the last step under 1e-7.

## Scores and the next starts (written 2027-01-01 04:03 UTC)
- D 7.2 start A ended SOLVED at 9.246608112082 after 5 h 12 min, 1.9 GB; forecast 9.2467 (-9e-5 off); the last noise-1e-19 step moved Delta by 1.6e-12; rows error 1.5e-9. My forecast of 1.8 to 2.5 h was wrong by a factor 2: the start sat at 3.5e-5 and stage a needed 30 steps.
- D 7.0: start A is ln(D-2) through 9 states (solved 7.2A and the log-grid 7.4 to 9.7), max|F| 2.1e-5; start B the same with mu x (1+5.9e-6). Forecast 9.6524 (ratio rule); the start says 9.65404. Each 4 to 6 h at 3 threads; 7.0B waits for the 3 threads of 7.2B. Accept if the last exact step moves Delta by under 1e-7 and A and B meet within 1e-7.

## D 7.2, second start scored (2027-01-01 04:24 UTC)
- Forecast for 7.2 B (written 22:50): SOLVED, two Delta within 1e-7. Result: B ended SOLVED at 9.246605971960 (5 h 33 min, 1.9 GB, last step 8.5e-12, rows error 5.6e-9, constraint 8.6e-11); A is 9.246608112082. They differ by 2.14e-6: the forecast of 1e-7 failed by a factor 20.
- The starts were 9.246592 (A) and 9.246597 (B); each solve moved 1.6e-5 and 9e-6 and left its own Delta 2e-6 apart. The weak directions stay near the start, as the warning from solution 5 said.

## Flow program from the RT states at D 7.2 (2027-01-01 04:27 UTC)
- Forecast: the flow value at D 7.2 is near 9.246569174 (t5's interpolation); solves from A (9.246608112) and B (9.246605972) on grids G1 and G2 return to it within 1e-8 if the flow program leaves its start, and stay 3.7e-5 to 3.9e-5 off if it keeps it. Each solve 5 to 15 min on 4 threads, 1 to 2 GB.
- (04:30 UTC) Predict from flow states 7.05, 7.15, 7.25, 7.35, 7.4, 7.5 gives a start at period 9.246569176358. Forecast: the solves on G1 and G2 end within 1e-8 of it and agree with each other within 1e-9.
- (04:48 UTC) Results so far: flow from the RT states A and B does not start (series residual 0.18, step 0: the RT state is not a smooth enough start for the cone series), run stopped after A on G1. Flow from the predicted start: G1 9.2465691734474, G2 9.2465691850094, both NOT SOLVED by the program's own rule (next correction 1e-16 to 2e-15, goal 1e-17), period moves under 2e-17 at the end.
- Forecast for D 7.4 on G2 from the flow solve on G1 (8.874014986445): the flow states are all G1, G2 was 1.2e-8 higher at D 7.2, so G2 at 7.4 is near the stored 8.874014998613 within 3e-9. Solve 5 to 10 min, 4 threads.
