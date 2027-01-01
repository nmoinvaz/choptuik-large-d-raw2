# forecast.md: #1326 s4fill (times from `date -u`)

## Stage 1: periods and time per point (written 2026-12-31 19:57 UTC, before any solve)
- Periods: fc/fc.txt (written by fc/fc.py, polynomial in ln(D - 2) through the six nearest stored values, exact interpolation).
  Forecast error of that polynomial by leave-one-out: 1e-6 to 3e-6 at D 5.08 to 5.75 (spacing 0.1), 4e-5 to 3e-4 at D 6 to 8 (spacing 0.4 to 0.5).
  So the forecast is a check only after the points between are in; the solve's start must come from the walk's neighbors at spacing 0.1 to 0.15.
- Time per point: 40 to 90 min on 1 thread (the D 5.39 solve of I1326-low4-mm5 took 18 min on 2 to 3 threads of an M5 Pro under load).
  Peak memory 2 to 3 GB per solve on 96 points; 4 at once: 12 GB at most.
- Whole task: stage 3 is 13 points, stage 4 is 8, stage 5 unknown; with 4 solves at once 10 hours reach stage 3 and part of stage 4.

## Stage 2: known case D 5.39 (written before the run)
- Start predicted by order 6 in 1/D from the solved states 5.08, 5.18, 5.28, 5.3, 5.5, 6 (taper 32). Forecast: SOLVED, Delta 10.032947816 within 1e-6
  of the stored 10.03294781636, top quarter of harmonics below 1e-8, constraint below 1e-9, 45 to 90 min.

## Stage 2 and 3, first wave (20:04 UTC): scored, void

The wave ran 50 min on a binary built without `-C target-cpu=native` (no hardware FMA for the double-double kernel): jacobian 0 took 941 to 988 s
against 56 s in the stored run of D 5.39 (`I1326-low4-mm5/s4walk/M96/5.39.log`), and no job reached jacobian 1. Stopped at 20:54 UTC; its files are in st/4/void_r0 and void_r1.
Rebuilt native at 20:55 UTC into `target-native`. The forecast of 45 to 90 min per point is untested.

## Wave 1 on the native build (21:09 UTC): scored

The start of D 5.39 from the six solved states nearest in 1/D (5.08, 5.18, 5.28, 5.3, 5.5, 6.0) had max|F| 6.8e-6 and its Delta 1.9e-6 off the stored 10.03294781636;
`rtshoot newton` took a weak step of 1.5e-3 in its first noise stage and ended NOT SOLVED (constraint 2.8e-1, 21:26 UTC). D 5.8 and D 5.9, started from
two solved and four mapped or solved states, did the same (weak steps 4.6e-3 and 2.6e-2, then NaN pivots). D 5.6, whose start Delta was 6e-8 from the
forecast, goes on. The stage 2 forecast (SOLVED in 45 to 90 min) missed. The scan of start variants (scan_start.py, max|F| by `rtshoot resid`, no use of the
answer) at D 5.39: six or seven solved states give 3.2e-6 at best; adding the mapped 5.62 and 5.75 (eight states) gives 3.2e-7, Delta 1.1e-7 off.
The next runs take the variant with the smallest max|F| (drive.py --auto=1). Forecast: D 5.39 SOLVED within 1e-6 of 10.03294781636, 30 to 60 min.

## Scored (D 5.6, D 5.39)

| Point | Forecast | Result | Score |
|---|---|---|---|
| D 5.6 | period 9.48599971402, SOLVED in 60 min | SOLVED 22:14 UTC after 65 min, period 9.48599962224 (9.2e-8 from the forecast), constraint 7.5e-12, top quarter 4.2e-10 | period hit, time 5 min over |
| D 5.39 (known case, `--auto=1`, 9 states with mapped 5.62 and 5.75) | SOLVED within 1e-6 of 10.03294781636, 30 to 60 min | SOLVED 22:44 UTC after 61 min, period 10.03294781639 (+2.7e-11 from the stored value), constraint 4.1e-11, top quarter 1.0e-9 | hit (1 min over on time) |

The first known-case attempt from the six solved states alone did not converge (start max|F| 6.8e-6, NOT SOLVED at 21:26 UTC), so the pass above uses
nine states, mapped log-grid ones included, chosen by the smallest max|F| of `rtshoot resid` (no answer used).

## Revised forecast (23:35 UTC)

Another job on this machine (`out-ring4`, 4 logical CPUs) and the desktop indexer share the cores, so a solve takes 75 to 100 min, not 60.
Solution 4 points 5.7 and 6.1 SOLVED by 00:45 UTC (periods within 2e-6 of the polynomial through their neighbors).
By the 05:29 UTC cap I expect 6 to 8 more solution 4 points beyond 5.7 and 6.1 (6.2, 6.35, 6.5, 6.65, 6.8, 7 first); stage 4 and 5 will not be reached in full.
A point whose best start has max|F| above 1.5e-6 is not started; it waits for its neighbors.

## Scored (D 5.7, 5.8, 5.9, 6.1, 6.65)

| Point | Forecast period | Result | Score |
|---|---|---|---|
| D 5.7 | 9.24158819485 | SOLVED 23:50 UTC, 9.24158835249 (+1.6e-7), constraint 4.2e-12 | hit |
| D 5.8 | 9.00754764327 | SOLVED, 9.00754671975 (-9.2e-7), constraint 2.3e-12 | hit within 1e-6 |
| D 5.9 | 8.78377708152 | SOLVED 23:07 UTC, 8.78378546742 (+8.4e-6), constraint 1.3e-12 | miss (start was weak, Delta moved by 8e-6 in the solve) |
| D 6.1 | 8.36631820197 | NOT SOLVED 23:27 UTC (start max\|F\| 9.3e-7, weak step 6.3e-1) | miss |
| D 6.65 | 7.40356415033 | SOLVED 01:17 UTC after 2 h 2 min, 7.40356682305 (+2.7e-6), constraint 1.9e-14 | period miss; time 2x the forecast |

## Forecast at 03:42 UTC for the last 1 h 45 min

D 6.35, fresh start, `--accept=2e-6 --iter=8`: SOLVED with the stage 1e-12 or 1e-19 kept by 04:50 UTC, period within 2e-6 of the polynomial through its neighbors: 40% likely.
D 7.4 and D 6.5 resumes: SOLVED by 04:15 UTC, 70%. D 7.2 (started 00:00 at the default settings): SOLVED or NOT SOLVED by 04:00 UTC.
Solution 5 (stage 4) and solution 3 (stage 5) will not be started: there is no time for a 100 min solve.

## Scored at 05:05 UTC (the 03:42 forecast)

| Item | Forecast | Result |
|---|---|---|
| D 7.4 resume | SOLVED by 04:15, 70% | SOLVED 03:45 (stage 1e-19 kept by `--accept=2e-6`); but its period is 1.1e-5 from the neighbors' polynomial |
| D 6.5 resume | SOLVED by 04:15, 70% | not SOLVED at 05:05: first resume NOT SOLVED 03:53 (constraint 2.9e-8), second resume still in the 1e-19 stage |
| D 6.35 fresh | SOLVED by 04:50, 40% | not SOLVED at 05:05, still in the 1e-19 stage (Jacobian 2, weak step 8.8e-5) |
| D 7.2 | ends by 04:00 | stopped by hand at about 04:15 at Jacobian 11 after 2 h 50 min |
| Stages 4 and 5 | not started | not started |
