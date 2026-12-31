# Forecasts and scores, I1335-waves3

## F1: l = 64 on solution 2 (written 2026-12-31 03:31 UTC, before any run at l = 64)

waves_higher_forecast64.csv: growth ends at D 3.795 (rings alone); 3.803 (power, p fitted), 3.816 (l = 4, 8, 16), 3.810 (p = 1), 3.784 (p = 0.5), 3.793 (1 / ln L).
Runs: D 3.78125, 3.80625 (to solve with rtshoot), 3.83125. Forecast rates: D 3.78125 between +0.0 and +0.4, D 3.80625 between -0.3 and +0.1, D 3.83125 between -0.6 and -0.2.
Passes: the end within 0.01 of 3.800.
Time (from l = 32: N 583, 6400 steps, 1270 s main, 4150 s with checks): l = 64 has N 1164 and 12800 steps, 4 times the work: main about 1.4 h, one D with its three checks about 4.6 h
of one process. Memory: the factors are not kept, under 0.5 GB a process.

## F2: ring_waves.py's mode in the second program (written 2026-12-31 03:36 UTC)

Bar of the residual test, in waves_higher.py before any run of it: the projected mode returns over half an echo as exp(lambda T) times itself to 3e-2 (relative), and the fitted rate is within 5e-3 of lambda.
Forecast: solution 2 D 3.93125 l = 8 passes at degree 96 and 128; solution 3 D 4.1 l = 16 passes at some degree up to 192.

## F3: second program on solution 3 D 4.1 l = 16 at degrees 192 and 256 (written 2026-12-31 03:42 UTC)

Degree 128 gives +0.1668 + 0.0541i (spec run), 0.014 from ring_waves.py. Forecast: 192 and 256 give the grid program's +0.1793 + 0.0473i within 5e-3 and each other within 1e-3. Time: about 15 and 35 min beside three other runs.

## F4: ring_waves.py on finer grids, solution 3 D 4.1 l = 16 (written 2026-12-31 03:52 UTC)

dxi 0.02 gives +0.17928 + 0.0473i, 0.015 gives +0.18084 + 0.0495i. Forecast at dxi 0.01: within 2e-3 of +0.1815 + 0.051i. Time about 15 min. Second program at kappa 5 and 8, degree 128: one of them nearer to degree 192 than kappa 6 is.

Score F3: passed (192 and 256 agree to 6e-5) but the grid program's main grid is 7.6e-3 away: the forecast "within 5e-3" missed.
Score F4: at dxi 0.01 +0.181384 + 0.049129i: missed in Im (forecast 0.051), 5.4e-3 from degree 256, over the bar.

## F5: which program moves (written 2026-12-31 04:12 UTC)

Forecast: nt 3200 and kappa 8 at degree 192 move the second program by under 5e-4; dxi 0.0075 and 0.005 move ring_waves.py's Im up toward 0.0546. Time: 20, 10, 20 and 40 min.

Score F5: kappa 8 passed (2e-4 from kappa 6 at nt 1600). nt 3200 missed: degree 192 moves to +0.181571 + 0.050134i (4.4e-3 in Im), so the second program was short of time steps too.
dxi 0.0075 gives +0.18208 + 0.049i (the Im did not go to 0.0546: missed).

## F6: converged second program (written 2026-12-31 04:44 UTC)

nt 6400 at degree 192 and degree 256 at nt 3200 stay within 1e-3 of +0.181571 + 0.050134i; ring_waves.py at dxi 0.005 within 1e-3 of dxi 0.0075. The programs then agree within 2e-3. Time: about 1 h.

Score F6 (05:29 UTC): passed. Degree 192 with nt 6400 gives +0.181586 + 0.049982i and degree 256 with nt 3200 gives +0.181610 + 0.050140i, within 2e-4 of +0.181571 + 0.050134i.
ring_waves.py at dxi 0.005 gives +0.18238 + 0.051i (its log; the run was ended at iteration 16, its third rate not standing still), within 2e-3 of dxi 0.0075's +0.182076 + 0.049438i:
the "within 1e-3" part passed in neither part clearly (0.3e-3 in Re, up to 1.6e-3 in Im); the programs agree within 5e-3 on every grid.

## F7: solution 3's onsets by both programs (written 2026-12-31 05:58 UTC, before any run at D 4.05 and before the second program's run at l = 32)

l = 16 ends at D 4.157 by both programs on every grid (within 0.005). l = 32 at D 4.05 is within 0.05 of zero and the end lies between D 4.035 and 4.055; the second program agrees with
ring_waves.py within 5e-3 at l = 32 at degree 256 or higher. Time: ring_waves.py parts of l = 32 about 30 min each; second program about 1 h per D at degrees 256 and 320.

## F8: which value holds at D 4.16 (written 2026-12-31 06:18 UTC)

Degree 256 gives a second mode beside the leading one. Forecast: degrees 160 and 224 and kappa 8 at 192 have the leading eigenvalue within 2e-3 of -0.0108 + 0.2384i, and the mode of rank 1 at 256 (+0.0009 + 0.249i) is in none of them.

## F9: the leading rate at D 4.16, l = 16 (written 2026-12-31 06:40 UTC)

ring_waves.py: -0.012 (dxi 0.02), -0.004 (0.015), +0.0127 (0.0075). Forecast: dxi 0.005 gives +0.013 to +0.02; 20 times more damping at 0.0075 brings it back to within 5e-3 of -0.011; dxi 0.0075 at D 4.22 is negative.
Score F8 so far: degree 160 is -0.010745 + 0.237960i, within 5e-4 of 192.

## F9 partial score (2026-12-31 07:29 UTC)

dxi 0.0075 with damping 100 at D 4.16: -0.010920 + 0.239i, within 5e-3 of -0.011 as forecast. dxi 0.005 with damping 5 reads +0.024 at iteration 6 (forecast +0.013 to +0.02, so above it so far).

## F10: damping 100 (written now)

dxi 0.005, damping 100, D 4.16: within 2e-3 of -0.011. dxi 0.0075, damping 100, D 4.1: within 2e-3 of +0.1816.

## Scores at 2026-12-31 08:28 UTC

F8 passed: degree 224 gives -0.011882 + 0.238878i and kappa 8 at 192 gives -0.010821 + 0.238419i; neither has +0.0009 + 0.249i.
F1 end: passed. Linear between D 3.78125 (+0.286442) and 3.80625 (-0.070312) the end is 3.8013, within 0.01 of 3.800. Rates: all three inside their forecast ranges.
F1 time: missed. The main run of l = 64 took about 5700 s (1.6 h) with --ntop=1, after one stopped attempt of 1.9 h.

## F11: the imaginary part at l = 32 (written 2026-12-31 09:16 UTC)

D 4.05: second program, degree 320, 3200 steps: -0.028383 + 0.145853i; ring_waves.py main grid -0.029269 + 0.123743i. Forecast: the grid 0.75 as fine gives Im 0.13 to 0.14, dxi 0.006 gives Im within
0.008 of the second program's, and the real parts stay within 3e-3 of each other. Degree 384 and 6400 steps move the second program by under 2e-3.

## F12: the second program's time step at l = 32 (written 2026-12-31 09:57 UTC)

Degree 320 at D 4.05: 3200 steps -0.028383 + 0.145853i, 6400 steps -0.025906 + 0.135129i. Forecast: 12800 steps move by under 1.5e-3 from 6400 (|dRe| + |dIm|) and end within 5e-3 of ring_waves.py at dxi 0.006.
Degree 384 with 6400 steps is within 1e-3 of degree 320 with 6400. Time about 90 min per 12800 run.
Score F11 so far: the grid 0.75 as fine gives Im 0.129 at D 4.05 (forecast 0.13 to 0.14: just under).

F13 (written 2026-12-31 10:58 UTC, before the runs). ring_waves.py with damping 100.
- D 4.0 l 32, grid 0.006: growth within 0.005 of +0.246 (second program, 320 and 6400 steps), imaginary part 0.13 to 0.145; 60 to 75 min.
- D 4.0 and D 4.05 l 32, grid 0.0089: within 0.005 of the grid 0.006 values; 40 to 55 min each.
- D 4.1 l 16, grid 0.005: within 0.004 of the grid 0.0075 value; 20 to 40 min.
- solution 2, D 3.80625, l 64, main grid: growth within 0.004 of -0.0703 (the damping 5 value), so the onset moves under 0.0005; 90 to 120 min.

F13 scores so far (12:25 UTC): D 4.0 l 32 passed (+0.24582 + 0.1398i, 63 min). D 4.1 l 16 passed (+0.18161, 0.00005 from grid 0.0075, 39 min).

F14 (written 2026-12-31 12:25 UTC, before the runs). ring_waves.py, damping 100, solution 3, l 32.
- D 4.1: growth -0.29 +- 0.03, so the onset by a parabola through 4.0, 4.05, 4.1 moves under 0.002 from the straight line's 4.0453; 45 to 70 min.
- D 4.05, grid 0.0089, half time step and half inner edge: each moves the growth by less than 0.003; 50 to 100 min.

F15 (written 2026-12-31 13:19 UTC, before the run). wave_second.py, D 4.05, l 32, degree 256, 6400 steps: growth within 0.001 of -0.0259, imaginary part within 0.002 of 0.135; 45 to 75 min.

F16 (written 2026-12-31 13:38 UTC, before the run; after F13's solution 2 run at l 64 came in at -0.0787, outside its 0.004). ring_waves.py, damping 100, solution 2, D 3.83125, l 32, grid 0.006: within 0.003 of the main grid's damping 5 value +0.0484; 55 to 80 min.

## Scores at 2026-12-31 14:37 UTC

F2 passed: solution 2 at degrees 96 and 128; solution 3 at 128 and 192 (96 fails).
F7 ends passed: l = 16 4.1566 to 4.1568 by both programs at damping 100; l = 32 4.0446 to 4.0453. The second program passes its own test at l = 32 at D 4.0 and not at D 4.05. Times missed (second program about 1.5 h a run at 6400 steps, 3.2 h at 12800).
F9 missed for dxi 0.005 at damping 5 (+0.0226, above +0.02). Damping 100 at 0.0075 passed. D 4.22 negative (read at damping 100 only).
F10 passed.
F11 missed: Im 0.106 at dxi 0.006, damping 5; real parts 0.04 apart there. 6400 steps moved the second program by 0.011.
F12: 12800 steps passed (4.8e-4). Within 5e-3 of ring_waves.py at 0.006: passed at damping 100, missed at damping 5, which the forecast meant. Degree 384 within 1e-3: missed at D 4.05 (1.6e-3). Time missed.
F13: D 4.0 and 4.05 at 0.0089 passed; solution 2 at l 64 missed (-0.0787, 0.008 from -0.0703).
F14: D 4.1 rate missed (-0.3257). Onset passed (4.0453 +- 0.0002, the interpolation's spread). Half step passed (1.1e-4). Half edge not run.
F16 missed: +0.0522, 0.0038 from +0.0484 (and 0.0006 from the 0.75 grid's damping 5 value).

F17 (written 2026-12-31 14:38 UTC, before the run). ring_waves.py, damping 100, D 4.05, l 32, grid 0.0089, half the inner edge: the growth moves by less than 0.0005 from -0.02700; 25 to 40 min.
F17 score 15:05 UTC: passed (-0.02700 + 0.1342i, the same to the digits printed; 26 min).
