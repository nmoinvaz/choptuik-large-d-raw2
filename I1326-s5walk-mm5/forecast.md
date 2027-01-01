# Forecasts of the walk of solution 5 from D 6

## 2026-12-31 16:22 UTC: periods, before any solve of this walk

Two rules, both starting from the solved D 6 point and solutions 2, 3 and 4 (`probe/forecast.py`).
Rule 1 carries P5/P4 at D 6 down as P4/P3 changes with D. Rule 2 carries (P5−P4)/(P4−P3) at D 6 down as
(P4−P3)/(P3−P2) changes with D. Neither is fitted to anything below D 6 for solution 5.

| D | rule 1 | rule 2 |
|---|---|---|
| 5.875 | 10.831 | 10.818 |
| 5.75 | 11.217 | 11.190 |
| 5.5 | 12.049 | 11.988 |
| 5.25 | 12.955 | 12.854 |
| 5.125 | 13.435 | 13.313 |
| 5 | 13.934 | 13.792 |
| 4.75 | 15.002 | 14.827 |
| 4.5 | 16.187 | 15.995 |
| 4.25 | 17.509 | 17.305 |
| 4 | 18.983 | 18.742 |

Rule 2 is the better bet: rule 1 lies above the coordinator's 18.81 ± 0.03 at D 4, and rule 2 is 0.07 below it.

## Time per point

One point is two solves on 128 harmonics (noise to 1e-19, then to 1e-22). At D 6 on 3 threads they took 51 and
33 minutes. On 6 threads, with J in double-double: 30 to 50 minutes a point. With rounded f64 factors and one
exact stage: 15 to 30 minutes. Below D 5 the smallest singular values rise and the second solve may not be needed.
192 harmonics will be needed near D 4.25 and cost 3 to 5 times as much.

## 2026-12-31 16:22 UTC: D 5.875

From an order-7 prediction in 1/D (start max|F| 3.3e-5, `probe/p5875.txt`), 6 threads for each setting.
Forecast: the exact setting solves, Delta 10.8180 ± 3e-4; the fast setting has about an even chance, since the same
step diverged before from a start of 8.4e-5. Peak 4 to 5 GB each, 30 to 60 minutes.

## 2026-12-31 16:23 UTC: scores

- The exact setting of D 5.875 from the predicted start did not solve (forecast: solves). Its first weak step was 6.7e-1:
  with exact factors at the first Jacobian the whole step is taken from a state off the strong directions (`exact/5.875.a.log`).

## 2026-12-31 16:30 UTC: does the period depend on the start?

A stage that ends at noise 1e-19 does not resolve a direction of sigma 1e-14 (sigma × prior = 1e-19), so every point
now ends with exact factors at noise 1e-22, 1e-24, 1e-26 and tolerance 1e-9 (`polish.sh`).
- D 6, the stored state polished (`meet/6_a`): 6 threads, 20 to 45 minutes. Forecast: it moves from 10.46599194 by more
  than 1e-6.
- D 5.875, the fast solve polished: the same time. Forecast: Delta moves from 10.8180608 by 1e-7 to 1e-4.

## 2026-12-31 16:48 UTC: the D 6 polish restarted, D 5.875 polished

- `meet/6_a` with the ladder from noise 1e-19 and steps of 1e-9 at every stage stayed at 1e-19 for three Jacobians,
  Delta +- 1e-6 throughout: forecast (moves by more than 1e-6) not scored. Restarted from the stored state at 1e-22,
  1e-24, 1e-26 (`polish2.sh ... end`). Forecast: 15 to 60 minutes, Delta within 3e-5 of 10.46599195.
- `meet/5.875_a`: from the fast state, noise 1e-19, 1e-22, then the end stages. Forecast: 40 to 90 minutes.
- The fast D 5.875 stage ended at 16:48, after 1546 s, with stage 1e-15 kept (Delta 10.81806081, error by the rows 6.1e-8): its
  steps at 1e-17 did not fall below 1e-9, and sigma fell from 1e-12 to 1e-21 along the way.

## 2026-12-31 18:02 UTC: the cut raised to 1.5e-2 (folder r2)

- Cause of the stalls in `meet`: the 255th singular value moves between 1e-3 and 9e-3, across the default cut.
  Every Jacobian with 255 weak directions gave quadratic strong steps, those with 254 stalled.
- Forecast: each Jacobian now counts the same number of weak directions (256) and its strong steps go below 1e-20.
  D 6 reaches the stage 1e-26 within 60 minutes, Delta within 3e-5 of 10.46599195. D 5.875 mid stage within 45 minutes.

## 2026-12-31 18:45 UTC: the start moved by 1e-4 at D 6 (r2/6_k10)

- `r2/6_a` with the cut raised: strong solves quadratic, 256 weak directions every time, but the weak steps stay near
  1e-5 and Delta chatters between 10.46599189 and 10.46599201 over seven Jacobians. No stage reaches steps of 1e-9.
  Score of 18:02: the strong steps yes, the stage 1e-26 no.
- Forecast for `6_k10` (`--kick=1e-4`, 8 Jacobians): Delta comes back into 10.4659918..10.4659921 within 50 minutes.
- `r3/5.875_a` (cut 2.8e-2, 4 sweeps) still stalls at its first Jacobian; a direction across the cut is not the whole cause.

## 2026-12-31 18:57 UTC: the walk down for starts (down/, not counted points)

- New order of work: fast starts from D 5.75 to 4.6, then proper solves where the lowest singular value is above 1e-16.
- D 6 and 5.875 are used as they stand. The start moved by 1e-4 at D 6 (`r2/6_k10`) threw the weak step to 1.9e-2.
- Forecast: D 5.75, 5.6, 5.45, 5.3, 5.15, 5, 4.85, 4.7, 4.6 each solve with steps below 1e-6 on 128 harmonics, about
  15 min each on 12 threads, done by 21:30 UTC. Delta by rule 2 of the period forecast within 0.05.
- Forecast: the lowest singular value passes 1e-16 between D 4.85 and 4.6 (solution 4 passed it near D 4.6).

## 2026-12-31 18:58 UTC: down2/, D 5.875 solved again from the D 6 to 6.6 states, prior 1e-6

- The first round stopped at D 5.75: the D 5.875 state of fast/ had drifted in the weak directions.
- Forecast: D 5.875 solves below 1e-6 within 15 min, and the D 5.75 start through it then has max|F| below 6e-4.

## 2026-12-31 19:30 UTC: score of 18:58

- D 5.875 from the smooth start: stage 1e-19 passed at 12 min (weak step 6.8e-7), Delta 10.81802688, constraint 9.1e-10,
  error by the rows 1.2e-8. The stage 1e-22 only chattered, so the run took 30 min, not 15. The D 5.75 start through it
  has max|F| 1.1e-4: that part held.
- This Delta is 3.4e-5 below the one of fast/ (10.81806081). The two starts differed by the same, so at D 5.875 the
  period still follows its start.
- From D 5.75 on the last stage ends at its first exact step (--tol=1e-4): it is there for the lowest singular value.

## 2026-12-31 20:09 UTC: middle goal 3e-5 from D 5.6

- D 5.75: the weak steps at the stage 1e-19 chattered between 1e-6 and 4e-5 and Delta held within 3e-6, so the run kept
  the stage 1e-12 (Delta 11.18866613) with no exact singular value. Top quarter 4.6e-7: above 1e-7 already.
- Forecast with --pass=3e-5: each point ends at the stage 1e-22 after one exact Jacobian, about 10 min each, D 4.6 by
  21:45 UTC.

## 2026-12-31 20:22 UTC: the walk down from filtered states

- Score of 20:09: D 5.6 did not solve. The start was rough: harmonics from 32 up (of 64) held 1.8e-4 at D 5.75, 4.7e-5
  at 5.875 and 7.5e-6 at 6, against 1e-7 or less in the states from 96 points. Each extrapolation multiplied them by 4
  to 6. With them cut (regrid to 64 points and back) the D 5.6 start has max\|F\| 6.2e-5 at order 8, before 2.9e-2.
- Forecast: D 5.6 solves in 15 min, D 4.6 by 22:45 UTC. Harmonics from 32 up will be needed below about D 5; the cut
  then moves to 48.

## 2026-12-31 20:41 UTC: walk without exact factors

- D 5.6: solved in 2 min (stage 1e-12), Delta 11.65594032. D 5.525: 10 min to stage 1e-19, Delta 11.89733198, lowest
  sigma by exact factors 3.2e-17.
- Forecast: from D 5.45 the walk stops at noise 1e-12 with f64 factors, 3 min a point, D 4.6 by 21:25 UTC. Lowest sigma
  by exact factors is then taken at chosen points.

## 21:01 UTC: walk from cleaned states, exact factors to noise 1e-22 (down5/)
D 5.45 by 21:25 UTC: Delta 12.14255 +- 1e-5, no bump back above the line exp(-d k) with d 0.45. d(D) x period: 5.45 to 5.55, so d(5) 0.40, d(4) 0.31.

## 21:12 UTC: D 5.45 to noise 1e-22 with exact factors (exact2/)
By 21:40 UTC: the exact lowest sigma between 1e-17 and 1e-16. Steps at 1e-22 stay above 1e-4 (as on M 96), Delta 12.14255 +- 1e-5.

## 21:31 UTC: walk4.sh, noise 1e-12 alone from cleaned starts, steps of 0.05 (down6/)
About 3 min a point: D 5 by 22:00 UTC, D 4.6 by 22:30 UTC. Delta 13.79 +- 0.01 at D 5, 15.5 +- 0.1 at D 4.6 (rule 2), d 0.40 and 0.35.

## 21:41 UTC: does the 1e-19 stage with exact factors hold the high harmonics? D 5.35 (t535/)
By 21:55 UTC: the stage converges, the slope stays 0.44 +- 0.03 to k 22.

## 22:07 UTC: residual over lowest singular value of the states (svals/)
About 5 min a state, the last by 23:40 UTC. Below D 6 residual/sigma is above 1e-3 in every walked state, and the Newton step moves Delta by about +0.008 at 5.75 and +0.04 at 5.45.

## 22:38 UTC: Newton in 64 harmonics from exact2/5.45 (newt/5.45)
Forecast: converges quadratically to |F| below 1e-22 within 5 steps (~100 s each), Delta 12.14254 +- 1e-4, not 12.18. The 22:14 forecast (Delta moves +0.04 at 5.45) is wrong: the first step moves it -9.1e-6.

## 22:41 UTC: newt/5.45 scored: WRONG. Refused at step 1 (|F| 4.7e-8), no step taken.
## newt/5.45h40: the same with 40 harmonics
Forecast: converges, |F| below 1e-20 within 6 steps (~100 s each), Delta 12.14255 +- 1e-4.

## 22:42 UTC: the queue (queue.sh): 40 and 48 harmonics at D 6.25, 6, 5.45, two starts each
Forecast: D 6.25 reaches 9.81863086 from both starts to 1e-7; D 6 gives 10.46599 +- 1e-5 from both; 5.45 gives one period from both, 12.1426 +- 1e-3. About 10 min a run, all by 00:45.

## 22:47 UTC: D 6.25 refused from both starts (verdict.py, exit 1). The same at D 6.6 (ctrl.sh)
Forecast: refused again at step 1 (50%), about 4 min.
Scored 22:51 UTC: D 6.25 and 6.6 refused from both starts, 5.45 too. The queue stopped. The "about 10 min a run" forecast was 5x high (2 min, refused).
22:54 UTC forecast, D 8 (M 96, 40 harmonics): solved state within 1e-6 of the log grid 6.884854642214; Newton --harm=40 takes its first step from the moved start 50% (it never has), and then ends within 1e-6 of it 40% of all. Fast sums off, at D 6.6, 6.25, 6: |F| changes < 1e-28, lowest five sigma < 1%, ladder period < 1e-9 (t5's numbers, which I expect to hold, 90%); seconds +0 to +50%.
22:54 UTC scored: the D 8 noise solve NOT SOLVED (constraint 3.5e-4, period moved -1.8e-3). Wrong. Newton now starts from the 1/D prediction (known +1.9e-4).
23:18 UTC: the ladder without the prior stopped after one stage at D 6.6 (NOT SOLVED, mm/run_noprior); cmp.sh restarted with the walk recipe (--prior=1e-6). Forecast: each solve SOLVED, reached period stays within 1e-3 of the moved start (the prior holds it).
23:42 UTC forecast, --fast=1 left off (fast build): each solve SOLVED, period within 1e-9 of the --fast=1 solve, 2 to 5 times the seconds.
00:18 UTC forecast D 6 (correct period 10.4660938122): secant start with --fast=1 goes back below 10.46601 (prior holds the weak directions near the start fields) 60%, stays within 2e-5 of 10.466094 40%; mu-only start returns to 10.466 minus (10.46599) 80%; --prior=1e-4 moves the period by more than 1e-5 from the 1e-6 result and the printed error grows at least 10x.

## 01:03 UTC: scores
- Fast sums off: |F| changes below 1e-28 WRONG (up to 6.5e-25); sigma below 1% and period below 1e-9 right (below 1e-7 % and
  8.1e-17); seconds +0 to +50% WRONG for four of six (-26.5% to +16.7%, mm/table.txt).
- Newton in 40 harmonics from a moved start: never took a step (forecast 50%).
- 23:18 (the prior holds a moved period): wrong. At D 6.6 and 6.25 the ladder returned to the known period.
- 23:42 (--fast=1 left off): SOLVED right; period within 1e-9 WRONG (-1.4e-8 at D 6.6, +3.0e-9 at D 6); time +341% at 6.6
  and +97% at 6, as forecast.
- 00:18 (D 6): secant start goes back below 10.46601 (60%) wrong, it stays at 10.466075; mu-only start returns right;
  --prior=1e-4 moves the period by 1e-5 WRONG (at most 1.2e-7), printed error 100 times larger right.
