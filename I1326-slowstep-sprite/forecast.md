# Forecast for #1326 slowstep (written 2026-12-28, before step 1 ran)

Step 1 (step_fixed_D.py table):
- The limit is fixed to 1% (my bar) only where the steps have clearly turned: D 12 to 20. Time: under 1 minute per run.
- D <= 10: at most 3 or 4 usable steps (solution 6 at D 8 to 10, 7 from D 10.9), so cells are empty or refused.
- D >= 24: the steps still rise with k at D 24 and on; the two extrapolations will disagree by more than 1%, so cells are
  empty there. s(D) n^1.5 tends to 16 only at k/n above 5, far outside the solved range.
- Planted: a list with limit 14.5 (k^-1.5 correction) is recovered inside its stated error; linear growth, log growth and an
  oscillation are refused.
- The guess (step - s proportional to d_min): it will not beat a plain power of 1/k clearly; since d_min falls
  roughly like exp(-c k) at deep plateaus and 1/k^p fits the steps at D 20, I expect the plain power to win at D <= 20
  and neither to fit at D >= 24, where the steps rise.
Step 2: the arrival side (m near the zero going up) is close to one curve; differences between k and k+1 fall with k
  on the leaving side only if the plateau is long. Not sure; will report the largest differences.
Step 3: forecast: none of (a), (b), (c) fits within 2%; (b) with kappa from the state is nearest. The cone's dphi/dtau
  and the center's Y(0)/(2 sqrt n) stay 5 to 10% apart and the gap does not fall with k.
Step 4: no b = 2 pi/s, pi/s or 4 pi/s is found; the pass bar (2% at 8 D without a fitted constant) is not met.

## Scored (written after the first runs, 2026-12-28 ~12:15)
- Step 1: limit refused for D <= 10 (fewer than 5 steps) and D >= 24 (p < 1/2 or error > 1%): as forecast. Accepted D 11 to 20.
  The guess (step - s proportional to d_min) has data at 3 D only (14, 18, 20); it loses to 1/k^2 at 18 and 20. As forecast.
- Step 2: forecast "arrival side close, leaving not": forward differences fall with k (0.0124, 0.0111, 0.0106 at D 10), backward
  ones do not (0.053, 0.051, 0.049 at D 10; they rise at D 12 and 20). As forecast.
- Step 3: forecast "kappa_c and kappa_h stay 5 to 10% apart" was wrong in kind: |m| on the cone is not phi_tau at fixed x, since
  the cone moves in x (x_h - c = omega x_h'). At fixed tau phi_tau|_x = (cY - uZ)/(2 sqrt n) is uniform in x to 1.2% (s4, D 10).

## Scored at the end (2026-12-28)
- Step 3 forecast "(b) nearest, none within 2%": (b) is nearest and passes the 2% bar on psi and h from solution 4 (D 8.5, 10) and 5 (D 12);
  wrong for "none fits". Reason: psi(s) and h(s) hardly depend on kappa, so the bar is weak; Z fails for all (13 to 23%) from the time derivative.
  "kappa_c and kappa_h stay apart and do not fall": the comparison was wrong (see above); kappa(x) spread falls with k at D 10: 3.0, 1.2, 1.2, 1.2, 1.1%.
- Step 4 forecast "no b found, bar not met": right. 0 pairs in 9 pairs of solutions.
- Run times forecast: step 1 under 1 min (right, 8 s); the first measure run was not forecast and over-ran (10 min lost to 4 threads per process
  and an ODE run to u = 50); after uend = 4 and 2 threads the 14 states take about 7 min.
