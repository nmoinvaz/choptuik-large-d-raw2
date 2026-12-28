# Forecasts and their scores

## 1. D = 4 runs at Nx 32 to 36, M 32 (text written 2026-12-28 04:35 UTC; late)
This text was written after the case (Nx 32, M 32) had already finished (closed-form residual 5.0e-06 in the log of that time), so it is not a forecast of that case. Only the case (Nx 36, M 32) was still to come.
What it said: size 4224 and 4752 unknowns (companion 5280 and 5940, about 3 GB at peak); one l = 1 test about 4 to 6 minutes; one l = 2 shift about 1.5 minutes; at (32, 32) to (36, 32) a closed-form residual near 1e-6
and lam - 1 at 1e-2 to 1e-3 (erratic with Nx, as at D = 10); 40% that the l = 1 test passes at 2e-3 at D = 4.
Score: the (Nx 36, M 32) case crashed on memory (the old code held the absolute-value matrices); no usable score. With the later code (analytic background derivatives, no Hermite rows) the l = 1 test at D = 4 gave
lam - 1 = -5.9e-04 at (Nx 30, M 36), -4.4e-04 at (28, 36) and +6.0e-04 at (30, 32): passes at 2e-3, as the forecast's 40% allowed.

## 2. Production runs `run_prod.sh` (text written 2026-12-28 05:20 UTC; late: the first case, l = 2 at D = 10, was started at 05:11 and had logged its even class when this was written)
Runs: l = 2 at D = 10, 8, 6, 5, 4, then l = 3 at the same D; each case 3 grids x 2 classes x 3 shifts, one case at a time. Time per case, from the l = 1 runs: D 10: 10 min, D 8: 10, D 6: 15, D 5: 25, D 4: 35;
l = 3 the same, so about 3 hours in all; l = 3 is cut to D = 10, 6, 4 if the cap needs it.
Result expected: stable eigenvalues (two other grids agree to 2e-3) at D = 10, 8, 6, a few per class, with real part -0.3 or lower; at D = 5 and 4 the l = 2 spectrum stays unconverged near Re lam > -0.5, and the
published slow mode of D = 4 (-0.0203 + 0.547 i) is not found by a blind search (70%). No growing stable mode (95%).
Score (written 2026-12-28 06:21 UTC): times of l = 2: D = 10: 10 min, D = 8: 5, D = 6: 2, D = 5: 2.6 (forecast 10, 10, 15, 25): too slow by 2 to 10 times at D = 6 and 5. Stable eigenvalues at D = 10, 8, 6: yes (2 and 2
per class at D = 10 and 8; 1 even and 3 odd at D = 6; Re lam -0.41 to -0.98). At D = 5 I forecast none and found 3 (even) and 2 (odd): wrong. At D = 4 none, and the published mode not found: right. No growing stable
mode: right.

## 3. D = 4 at the largest grid (Nx 30, M 44), `run_d4big.sh`
No forecast was written before this run: the queue started it at about 06:15 UTC on its own. A forecast written after its result would be post hoc, so none is given. Result: no eigenvalue stable to 2e-2; the
nearest to -0.0203 + 0.547 i is -0.0607 + 0.7274 i; 76 s per class.
