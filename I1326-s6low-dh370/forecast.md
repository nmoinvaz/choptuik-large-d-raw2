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
