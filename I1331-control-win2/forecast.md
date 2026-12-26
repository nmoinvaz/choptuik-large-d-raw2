# Forecasts for #1331 step 2 (written before each run; times from `date -u`)

## F1. First test: a and c from solve_constraints against the state (written 2026-12-26 10:35 UTC, before the code)
- Uniform grid, N cells across L0 (x = 1). Both are second order (trapezoid in w and in ln alpha), so the error
  falls by 4 per doubling of N.
- max over x <= 1 of |a_evo - a_state| about 1e-7 at N = 4096 and 4e-7 at N = 2048 (right within a factor 10).
- the same for alpha/a against c/c0: about 1e-6 at N = 4096.
- a failing result: an error that does not fall by about 4, or above 1e-3 (a wrong variable map).

## F2. Pilot (N = 2048 and 4096, no perturbation)
- Time: N = 4096, one echo, 8 threads, double-double: about 2 min (16,000 steps on 6,100 points). N = 2048: 40 s.
- Truncation: relative distance to the exact solution after one echo about 1e-3 at N = 4096, 4e-3 at N = 2048,
  ratio 4 (second order). Constant C in error = (C/cells_end)^2: C near 10, as NEAR_SECOND assumes.
- One echo to 1% by the unperturbed distance: about 26,000 cells, 1 h per run on 8 threads (coordinator: 26,000,
  43 min).

## Scores and F3 (2026-12-26 10:48 UTC)
- F1: a error 3.5e-8 (2048), 8.9e-9 (4096), ratio 3.99: second order, about 10x below the forecast 4e-7/1e-7.
  c error 3.8e-6, 1.05e-6: matches 1e-6. Passed.
- F2: WRONG. The 2048 pilot (cut 1.05-1.25) ends trapped at t = 0.41 (187 s): a horizon at r = 0.72 (x = 1.39)
  from the cut's ingoing pulse. Interior error up to there 1.6e-5, far below the forecast 4e-3.
- F3: the same run at 4096 cells traps at the same t to 0.01 (physics, not truncation), about 8 min. The second
  cut (1.15-1.35) also traps, at t = 0.45 +- 0.05, r = 0.79, about 3 min at 2048.

## F4. t5's plan: drop the cells outside the ingoing ray from x = 1.02 (written 2026-12-26 10:49 UTC, before the code)
Margin: 8 cells kept beyond the last cell inside the ray (4 stages of a step, each reaching 2 cells).
- Cells: the ray reaches x about 1.07 at one echo, so about 0.13 N cells are left: 265 at N = 2048, 530 at 4096.
  One echo needs NO regridding at 1%: I forecast a relative distance of about 1e-3 (2048) and 3e-4 (4096) after
  one echo. A second echo would leave 0.016 N cells and would need regridding.
- Cut 1 against cut 2: bit-identical inside the ray, because the arrays end near x = 1.024, before the first cut
  starts at 1.05. So that comparison cannot show truncation-level convergence; the x1.5 run can.
- Outside data x1.5 (from x > 1.02): the jump sits on the ray itself and smears a few cells inward, so the maximum
  over ALL cells inside the ray will be of order 1e-2 to 1e-1 near the edge and will not fall by 4 with cells.
  Over x <= 1 I forecast below 1e-6, falling with cells.
- Control r_edge = 1.3: the two cuts differ by order 0.1 between x = 1.05 and the ray.
- Time, 8 threads on the loaded machine: 2048 one echo about 3 min, 4096 about 10 min.

## F5. Times after the first timing (2026-12-26 11:05 UTC)
Compiled code: 1.7 us per point-step on one thread; numba compiles 30 s per process. So one echo takes about
2048: 45 s, 4096: 80 s, 8192: 4 min, with 8 one-thread jobs at once. The wide (r_edge 1.3) runs trap near t = 0.41.

## F6. Array end by quadratic extrapolation of its last 2 cells, ray still 1.02 (written 2026-12-26 11:12 UTC)
- Error in 1 < x <= ray at k = 1 falls from 1.1e-3 to about 1e-5 at 2048; x <= 0.9 unchanged to 2 digits.
- The junk still rides the cone: trap at about k = 11 (2048), 12 (4096), 13 (8192), 14 to 15 (16384). Each doubling
  of the cells buys about 1.1 sample times (a factor 4 against 3.6 per Delta/16). One full echo (k = 16) is NOT
  reached at 1.02. Risk 1 in 3 that the extrapolation itself is unstable and ends the run earlier.

## F6b. t5 (11:13): only 2048 and 4096 at ray 1.02 with extrapolated end, then stop
F6 stands: trap near k = 11 (2048) and 12 (4096). Is the junk smooth? I forecast it is at the cell scale near the
ray (second difference of the error comparable to the error), and smooth below x = 1.

## Scores of F4, F6 (2026-12-26 11:17 UTC)
- F4 (ray 1.02): WRONG on the main point. It traps at half an echo (k = 9-10); the cells left forecast was never
  tested. Cut 1 against cut 2 bit-identical: right. x1.5 run: order-1 between cone and ray: right; x <= 1 below
  1e-6: right at 4096 (2.2e-8), wrong at 2048 (1.4e-4). Control at 1.3: right.
- F6 (extrapolated end): 2048 traps at k = 10-11 (t = 0.644 against 0.608 before): right. "Junk at the cell scale"
  (F6b): WRONG, it is smooth (cell-scale part below 1e-4 of the error, no sign changes), growing into x = 1..ray.

## F7. t5 step 1, ray from x = 0.847 ending at tau0 + 9/8 Delta (written 2026-12-26 11:17 UTC, before the runs)
- No trap. Time: 2048 1 min, 4096 2 min, 8192 5 min, one thread each.
- Relative distance inside the ray at k = 4, 8, 12, 16 at 4096: 4e-6, 3e-4, 5e-4, 1e-3 (within a factor 5);
  4 times that at 2048, a quarter at 8192. Order 2.0 +- 0.2 at all four.
- Control, Delta x 1.01 in the data: about 1e-2 at k = 4, order below 0.5 from 4096 to 8192.
- Period from the zeros: within 0.1 % at 4096 and 8192 (needs k = 17, x_ray there 0.11).

## My number for step 3 (written before seeing the second agent's)
The state is solution 1 (Delta = 2.111140), whose one growing mode has lambda = 1/gamma = 2.1108: factor 86.16 per
echo. t5's 2.33-2.72 and 218-538 are solution 2's (Delta 2.3133). I expect 2.11 +- 0.02 here.

## F8. Two diagnostics on the end error, 2048, to k = 8 (written 2026-12-26 11:30 UTC; not part of the control)
- margin 64 instead of 8: the layer moves out with the end; x <= ray at k = 4 falls from 4e-3 (max near the ray) to
  the interior 5e-6; at k = 8 the end junk has formed a surface in the margin and the run slows or still traps.
- no extrapolation (the code's outgoing condition at the end): at k = 4 about 10x worse than with it.

## F9. Array end at kappa = 1.149 from x = 1 to the centre at tau0 + 9/8 Delta (written 2026-12-26 11:34 UTC)
At tau0 + Delta/2: x = 0.765, 1090 cells inside (4096). At tau0 + Delta: x = 0.253, 62/125/251 cells.
- in: no trap, reaches k = 17. Distance over x <= 0.99 x_end at k = 4, 8, 12, 16: at 2048 about 2e-5, 6e-4, 8e-4,
  2e-3; 4096 3.7 times smaller; order 1.9 +- 0.2. 2048 1 min, 4096 2.5 min.
- slow (kappa 0.98): junk again: at Delta/4 or /2 more than 10 times the control's distance, or it ends first.
- cubic against quadratic: inside, below 1e-2 of the truncation error.
- indelta (smooth): distance at tau0 about 3e-3 at both grids (no convergence), 0.1 to 1 at tau0 + Delta, or it
  collapses before; the period off by more than 1 %.
Why the old Delta x 1.01 run died at t = 0.08: its data restarted from the stored nodes with a wrong omega, leaving a
jump of 1.2e-3 at x = 0.1, ..., 0.7; the jump at x = 0.1 reaches the centre at t = 0.1 and focuses (r^-9).

## F9 score (from table_tmp.csv and early.py, 11:44 UTC)
in: held (reaches k = 17; distances 1.3e-5, 6.9e-4, 2.9e-4, 4.4e-3 at 2048, order 1.81 to 1.88). slow: held (ends at
t = 0.51). cubic: held (at most 0.013 of the truncation error at 4096). indelta: held in kind (start 6.1e-3, not
3e-3; dies at t = 0.216).

## F10. 8192, the bumps and the scaled start (written 2026-12-26 11:44 UTC, before the runs)
- in_8192: distances at Delta/4, /2, 3/4, 1 about 9.5e-7, 5.2e-5, 2.2e-5, 3.5e-4; period 2.11119 +- 0.00005. 12 min.
- bump6, bump7: the two factors equal to 1e-3. Rate from 8 -> 16 and 9 -> 17: 2.11 expected (solution 1, 86.16 per
  echo); decaying modes still present over half an echo could put it 5 % off, so 1 % is not sure. 4096 and 8192 agree
  to 0.5 %.
- scale (Pt x 1.01): distance 1e-2 at tau0, nonlinear before the echo ends; no 86 per echo from it.

## F10 score (table_tmp.csv, 17:49 UTC)
in_8192: held (9.9e-7, 5.4e-5, 2.2e-5, 3.6e-4; period 2.111175). bump: failed. Factors 0.004, 0.095, 8.4 by grid and
not linear in the size: each run moved its own end. scale: left the solution; the 4096 run sat 6 h at the step cap.

## F11. Perturbed runs replaying the control's steps, cells and end (written 2026-12-26 17:49 UTC)
- in_N rerun: samples bit for bit as before. self_2048 (replay, no bump): bit for bit in_2048.
- bump6 and bump7: factors equal to 1e-3 on each grid. Grids agree better than before; whether the rate over half an
  echo is 2.11 to 1 % is open: I put 40 % on it at 8192. 25 min in all.
- scale: distance 8e-3 at tau0, rate not the mode's; ends or leaves before k = 17.

## F11 score (18:08 UTC)
Failed: with the replay the bumps came out as before. Cause: the bump was rounded to float64, about eps 1e-16 per cell,
grid noise that focusing at the centre amplifies by about 1e16 on 4096 cells (where2.py: the whole size dependence sits
at r < 0.02; odd in eps to 5e-5; bump 1e-20 shows dd rounding alone stays at 4e-13).

## F12. Bumps in double-double (written 2026-12-26 18:08 UTC, before the runs; 15 min)
- 1e-6 against 1e-7 on 4096 and 8192: central d/eps within 1 %, sign flip to 5e-5.
- growth over half an echo: now the same on 4096 and 8192 to 5 %. Rate: 2.11 to within 10 % with probability 0.5, to
  within 1 % with 0.2 (gauge part and decaying modes over one echo only).
- f64 runs reproduce the old numbers to the digit or two.

## F13. Third lobe (written 2026-12-26 18:33 UTC): end to the centre at tau0 + 30 Delta/16, kend 25
- No junk: I_1, I_2 equal the in_N values to 1e-6 (both ends are spacelike). Fourth zero near t = 0.8124.
- Grid differences: lobe 3 over lobe 2 near -9.3, within 3 %, on 2048-4096; 4096-8192 within 5 %. 15 min.

## F14. A perturbation shaped like the mode (written 2026-12-26 18:34 UTC, before the runs)
Shape: in_4096 - in_8192 at tau0 + Delta/2, fitted (shape_4096.npz), size 1e-6 and 1e-7, both signs, replayed on 2048
and 4096. If the bump only overlapped the mode weakly, this one's change of I goes from lobe 1 to lobe 2 by -9.28
within 5 % (I put 80 % on it). If not, the scheme removes the mode from perturbations.

## F15. Perturbations run to the third lobe (written 2026-12-26 18:42 UTC, before the runs)
Replayed on long_4096 and long_8192: the mode shape (1e-6, 1e-7) and the bump (1e-6). No truncation source feeds a
replayed difference, so its lobe ratio is the discrete evolution's own growth. Lobe 2 to 3, mode shape: -9.28 within 3 %
(70 %). Bump: the same within 10 % if the mode dominates it by then (50 %). K (extremum times distance from the zero
before) exists on 4096 too; I_3 only on 8192. Lobe 1 to 2 is not a rate: the start's other parts are still there.

## Scores of F13 to F15 (2026-12-26 19:06 UTC, from near_start_control.csv)
- F13: K_1, K_2 of long equal in's to 9 digits: held. Fourth zero 0.812391: held. Lobe 3 over 2 within 3 %: FAILED.
  2048 and 4096 go non-finite or trap before the fourth zero; K on 4096 - 8192 gives -9.85 (6 % off).
- F14: FAILED (80 %). Lobe 1 to 2 of the mode shape is +741.
- F15: FAILED on both. Mode shape -6.1 (70 %); bump -1.27 (50 %).
