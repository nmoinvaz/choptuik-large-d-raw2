# Forecast (written 2026-12-27 before the runs)
Run 1: far_weighted_quad.py phiabs on u_13_90_100.npz, nu1 91, J 90, N 100 (as in far_weighted_quad.csv), then N 130 and N 160, Ls 100.
Question: does the cut of the output powers at N = 100 move C, R, sqrtCR of D2 (J0 90 and 45)?
Forecast: N 100 reproduces the CSV (C 0.216873) to 6 digits. N 130 changes C and R by less than 2% (the column of input power 91
loses its tail above 9 powers, decay about 0.6 per power), N 160 differs from N 130 by under 1e-3. Time: about 4 minutes at N 100, about 8 at N 130, about 14 at N 160.

## Scored (2026-12-27 01:5x)
N 100 reproduces the CSV: C 0.216873, R 0.215146, sqrtCR 0.216008 (hit). N 130 and N 160 agree to 8 digits: C 0.218473 (+0.74%), R unchanged,
sqrtCR 0.216803 (+0.37%) at J0 90, nu1 91. Forecast "under 2%" hit; "N 160 differs from N 130 by under 1e-3" hit (differs by 1e-9).
Extra runs forecast: nu1 27: C and sqrtCR rise by 1 to 3% at N 130 (the window above the input power is narrower relative to the sum's mass there); nu1 109: under 1%. About 4 minutes each.
