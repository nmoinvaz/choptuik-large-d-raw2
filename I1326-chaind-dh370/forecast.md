# Forecasts for item 3 (chaind, dh370)

## F1 (written 2026-12-29 00:24 UTC, before any run)
Machine: dh370, 12 cores, 31 GB with other jobs at 14 GB; I use at most 2 jobs, one thread each, nice 19, ulimit -v 4.5 GB each (8 GB in all).
Solutions 6 and 7 at D 300 and 1000: not run. No conv_v state of them exists on this machine or in the raw repository (only the low-D walk states
of out-1326math and the M 17 walk file), and conv_v's walk from D 20 to 300 at M 49 plus a spectrum at n about 6000 does not fit in 8 GB and the time.
Solutions 3 and 4 at lower D: sol 3 D 44 and 40 by `continue` from the D 58 state (J 60, M 33); sol 4 D 45 and 35 from the D 55.0 state (M 41, cut to J 100).
Models' forecasts of the dots: chain_finite_forecast.csv (M3 N is the best of the rule's round, M10 and M9 of round 2, post hoc).
Time forecast, one thread: continue 4 D of sol 3: 4 x 10 min; spectrum block A (J 60 M 33 n 4148) 12 min, B (M 29) 9 min, winding 2 min each.
Sol 4 (J 100): continue 2 D: about 40 min; A (M 21, n 4444) 15 min, B (M 25, n 5252) 20 min.
Result forecast: sol 3 at D 44 and 40: 5 growing modes, known modes within 1e-3 (J 60 may be short at D 40: rho_v grows as D falls).
Sol 4 at D 45: 7 growing; D 35: the pair m = 1 gets near the real axis (the models put its Im at 0.01 to 0.23): the count may change, which would be a result.
Dots: within 0.1 of M10's forecast for sol 3 D 44 (round 2 split B worst was 8% of a step = 0.09 at D 46).

## F2 (written 2026-12-29 00:33 UTC, after the stored reordering at 00:31)

Order asked by the maintainer: solution 4 at D 45 then 35; solution 3 at D 44, 40, 28; solution 2 down to D 35, 28, 20.
Changes to F1:
- No conv_v state of solution 2 at D 46.1451 exists (raw2 I1326-finite-modes has spectra only; its states were not saved).  Solution 2 is continued from its stored D 55 state (M 33, J 60): steps 46.1451, 35, 28, 20.  D 46.1451 is a stepping stone (its rates are in the table already).
- Solution 3 continues from the D 40 state to D 34 and 28 once its first continue (D 52, 48, 44, 40) ends.
- Solution 4's continue (D 50, 45, 40, 35, M 33, J 100; the M 41 first try ran out of its 6 GB) is the first job; its spectra (A: J 100, M 21; B: J 100, M 25, winding at 0.25 and 0.125) follow.
- Two lanes: lane 1 sol 4 (peak about 4.5 GB for the continue, 3.9 GB for B); lane 2 sol 3 continue, sol 3 D 28, sol 2 continue, then spectra of sol 3 and sol 2 (about 2.5 GB). Together under 7 GB.
Result forecasts (chain_finite_forecast.csv, models fitted on every stored rate; round 1 M3, round 2 M6, M7, M9, M10; these are not tuned to the new points):
- Count of growing modes stays 2k - 1 (3 for sol 2, 5 for sol 3, 7 for sol 4) as at D 46 to 2935, unless the first pair drops to the real axis.  The models disagree about that: at sol 4 D 35 the Im of the first pair is 0.53 (M3 N), 0.010 (M6), 0.11 (M10) of omega-units 1; at sol 3 D 28 0.36 (M3 N) to 0.18 (M10); at sol 2 D 20 0.0 (M3 N) to 0.30 (M10).
- The real rate (m = 0) forecasts spread 1.52 to 1.87 at these D.  The runs will say which.
Time forecasts (sprite times, divided by 2 for this slower core; unverified): sol 3 continue 4 steps 15 min, sol 3 D 34 and 28 10 min, sol 2 continue 4 steps 15 min, sol 4 continue 4 steps 30 min.  Spectra: sol 3 per D (A with winding at two step sizes + B) 8 min; sol 4 per D 20 min; sol 2 per D 6 min.
Score after the runs.

## F3 (the stored forecasts, received 2026-12-29 01:08 UTC, written by the maintainer before the runs below; not mine and not used to tune any model)

Solution 3, first pair Im (absolute, as in the rates tables): D 37 0.37; D 34 0.30 to 0.32; D 31 0.20 to 0.26; D 28 still a pair, 0.08 to 0.19; the pair meets the real line between D 24 and 29.
Earlier the maintainer forecasts (01:05): D 44 0.476 (run: 0.479804), D 40 0.414 (run: 0.422596).
Rule from the maintainer: if D 28 still shows a pair, continue solution 3 to D 26 and 24 before solution 2; below D 40 raise J first when a known mode is off by more than 1e-3; block B at D 40 has its known mode off by 6.7e-3, noted in the CSV.

## F4 (the stored forecasts, written 2026-12-29 01:37 UTC before my runs on the accurate states; not mine, not used to tune any model)

Im of the first pair, middle (range). Spectra on the stored accurate states (rawpush-rt3 I1326-ninth-mm5/newton/nodes, J 170 to 200, periods equal to the table to 1e-12).

| Solution | D | Forecast |
|---|---|---|
| 3 | 39.11 | 0.408 |
| 3 | 32.5204 | 0.276 (0.256 to 0.288) |
| 3 | 27.8642 | 0.10 (two real rates up to 0.18) |
| 3 | 24.4812 | two real rates |
| 4 | 45.6005 | 0.338 (0.30 to 0.43) |
| 4 | 38.9488 | 0.18 (two real to 0.37) |
| 2 | 28.5071 | 0.416 (0.38 to 0.50) |
| 2 | 23.8003 | 0.25 (0.09 to 0.43) |

Order set by the maintainer: solution 3 at 39.11 (block A J 100 M 33, block B J 120 M 29), then 3 at 32.5204, 27.8642, 24.4812; solution 4 at 45.6005, 38.9488, 34.116; solution 2 at 28.5071, 23.8003, 20.4744; solution 5 last. Quote a point only when both blocks agree, the known modes hold to 1e-4 and the winding equals the list.

## F5 (model forecasts for the accurate-state targets, written 2026-12-29 02:29 UTC)

`chain_finite.py forecast` (models M3 N, M6, M7, M9, M10 fitted on all rows of mode_finite.csv, no new data) for solution 3 at D 39.11, 32.5204, 27.8642, 24.4812; solution 4 at 45.6005, 38.9488, 34.116 (plus the earlier 50, 45, 40, 35); solution 2 at 28.5071, 23.8003, 20.4744; solution 5 at 49.7935, 46.9096. File: solver/newmath/chain_finite_forecast.csv. Solution 3 at D 39.11 and 32.5204 had already been run when this was written (their inputs are not used by the models); the later D were not.

## F6 (the stored forecasts for solution 4 at D 34.116, received 2026-12-29 03:20 UTC, written before the run; not mine)

Still a pair just above its meeting (meeting at D 33.6, the same k/(D - 2) = 0.1266 as solution 3), or two real rates.

## Scores (written 2026-12-29 04:02 UTC; observed = first pair Im, accurate states, block A; blocks A and B agree to the digits shown unless noted)

| Solution | D | Forecast | Observed | Verdict |
|---|---|---|---|---|
| 3 | 39.11 | 0.408 | 0.408726 | hit |
| 3 | 32.5204 | 0.276 (0.256 to 0.288) | 0.287241 | inside the range, 0.011 above the middle |
| 3 | 27.8642 | 0.10 (two real up to 0.18) | 0.160407 | inside the range, 0.06 above the middle |
| 3 | 24.4812 | two real rates | two real rates 2.290089 and 2.050591 | hit |
| 4 | 45.6005 | 0.338 (0.30 to 0.43) | 0.346712 | inside the range, 0.009 above the middle |
| 4 | 38.9488 | 0.18 (two real to 0.37) | 0.240126 | pair, not two real; 0.06 above the middle (33%) |
| 4 | 34.116 | pair just above its meeting, or two real | pair, first pair Im 0.124677 (block A, known mode off 2.2e-3: block C pending) | pair |

Every forecast of the middle that missed, missed on the high side: the first pair's Im falls more slowly than the models and the the maintainer forecasts had it.
Model forecasts F5 are scored by `chain_finite.py scorenew` (chain_finite_new.csv); D 44 and D 40 forecasts (0.476, 0.414) were scored on J 60 states whose period is off the table and are not quoted.
