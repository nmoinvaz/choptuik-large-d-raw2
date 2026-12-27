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

## F4. the coordinator's plan: drop the cells outside the ingoing ray from x = 1.02 (written 2026-12-26 10:49 UTC, before the code)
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

## F6b. the coordinator (11:13): only 2048 and 4096 at ray 1.02 with extrapolated end, then stop
F6 stands: trap near k = 11 (2048) and 12 (4096). Is the junk smooth? I forecast it is at the cell scale near the
ray (second difference of the error comparable to the error), and smooth below x = 1.

## Scores of F4, F6 (2026-12-26 11:17 UTC)
- F4 (ray 1.02): WRONG on the main point. It traps at half an echo (k = 9-10); the cells left forecast was never
  tested. Cut 1 against cut 2 bit-identical: right. x1.5 run: order-1 between cone and ray: right; x <= 1 below
  1e-6: right at 4096 (2.2e-8), wrong at 2048 (1.4e-4). Control at 1.3: right.
- F6 (extrapolated end): 2048 traps at k = 10-11 (t = 0.644 against 0.608 before): right. "Junk at the cell scale"
  (F6b): WRONG, it is smooth (cell-scale part below 1e-4 of the error, no sign changes), growing into x = 1..ray.

## F7. the coordinator step 1, ray from x = 0.847 ending at tau0 + 9/8 Delta (written 2026-12-26 11:17 UTC, before the runs)
- No trap. Time: 2048 1 min, 4096 2 min, 8192 5 min, one thread each.
- Relative distance inside the ray at k = 4, 8, 12, 16 at 4096: 4e-6, 3e-4, 5e-4, 1e-3 (within a factor 5);
  4 times that at 2048, a quarter at 8192. Order 2.0 +- 0.2 at all four.
- Control, Delta x 1.01 in the data: about 1e-2 at k = 4, order below 0.5 from 4096 to 8192.
- Period from the zeros: within 0.1 % at 4096 and 8192 (needs k = 17, x_ray there 0.11).

## My number for step 3 (written before seeing the second agent's)
The state is solution 1 (Delta = 2.111140), whose one growing mode has lambda = 1/gamma = 2.1108: factor 86.16 per
echo. the coordinator's 2.33-2.72 and 218-538 are solution 2's (Delta 2.3133). I expect 2.11 +- 0.02 here.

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

## F16. Power iteration (written 2026-12-26 19:21 UTC, before the code and any pass)
End from x = 1.15 to the centre at tau0 + 30 Delta/16 (speed 1.161, x = 1.073 at k = 8), data window 1.2 to 1.4. Shape
fitted on x <= 1.05 and faded out over 1.02 to 1.05. One pass: control and control + E shape to k = 8, replayed.
growth = -sign(<next, previous>) |next| / |previous| (rms of (p, m), x <= 1, symmetry directions out), mode -9.2822.
Bars, the coordinator's: B1 last pass within 1 % of -9.2822 from both starts (shape guess, bump); B2 their last shapes within 1 %
rms; B3 4096 and 8192 cells within 1 % (growth and shape); B4 E = 1e-6 and 1e-7 within 1 %. "Settles" = the pass from
which growth stays within 1 %.
Mine: from the shape guess it settles at pass 3 to 5 (70 %); from the bump at pass 6 to 9 (50 %), since the bump holds
about 1e-5 of the mode the guess holds. B1 75 %, B2 75 %, B3 80 %, B4 90 %. Without the projection (from the bump): the
same final value, settling at least 2 passes later (the T* part falls by only 0.31 a pass). Sign not turned: +9.28.
One pass: 3 to 6 min on 4096 cells, 6 to 12 on 8192.
Full run with the last shape (lobes 1 to 2 and 2 to 3, I and K): all within 1 % of -9.28 if the mode is pure (60 %).

## F17. Why the chains diverged (written 2026-12-26 19:39 UTC, before the test)
Score of F16 so far: FAILED. All chains blow up at passes 3 to 4 (-25, -1935), the same at both sizes and grids. My
fade over x = 1.02 to 1.05 is 0.03 wide; the responses to shapes that carry it need degree 20 to 36, the first pass 8.
Test: pass 2 of chain A again with the fade over 1.10 to 1.25 (nothing else changed). Hypothesis holds if its growth
is -9.28 within 5 % and its round trip at degree 8 is below 1e-4; else it is not the fade. I put 60 % on it.

## F18. Chains restarted with the fade over 1.10 to 1.25 and the lowest degree meeting 1e-4 (written 2026-12-26 19:41 UTC)
F17 score: half right. The fade does not change the interior (growth -8.449501 both ways) but it left structure at x =
1 to 1.047 that the fit chased to degree 36; with the wide fade degree 8 closes to 1.4e-5. The diverged runs are kept
as sharp-*. Bars B1 to B4 unchanged. Forecast: A settles within 1 % by pass 4 to 6 (60 %); B1 65 %, B2 65 %, B3 75 %.

## F19. The pass map on a whole basis (written 2026-12-26 19:56 UTC, before the runs)
Chains so far: A oscillates (-6.4 to -9.8), its passes' span has a clean-looking eigenvalue -8.14 (not -9.28) and a
pair of size 5.46. Test: apply one pass to each of x T_k(u), T_k(u), k = 0..12 (u on x <= 1.25), and take the
eigenvalues at degrees 6, 8, 10, 12. Forecast: degree 8 gives -8.14 within 2 % (60 %). Degrees 10 and 12: within 1 % of
-9.282 (25 %), stay near -8.14 (25 %), or keep moving with the degree, which would mean the map in this norm has no
usable dominant eigenvalue (50 %).

## F20. The eigenvalue against the grid (written 2026-12-26 20:04 UTC, before any basis result)
Passes' span: 8.11 to 8.14 on 4096 cells (both starts, both sizes), 8.74 so far on 8192 (4 passes). Basis at degree 10:
2048 near 4.7, 4096 near 8.14, 8192 near 9.0 (second order to 9.28): (4 v8192 - v4096) / 3 within 2 % of 9.282 (50 %).

## F21. The matrix eigenvectors run directly (written 2026-12-26 20:17 UTC, before the runs)
F19 score: failed at degree 8 (-9.40, not -8.14); degrees 10 and 12 keep moving (-10.8, -50), as the 50 % branch said.
Test: one pass of the degree-6, 8 and 10 eigenvectors themselves. The matrix is right for a degree if the pass returns
its eigenvalue within 1 % with cos 1.000. Forecast: degrees 6 and 8 pass (55 %), 10 fails (70 %). If the direct run
disagrees, the matrix superposes something not linear or not projected out and its eigenvalues do not count.

## F22. Grid study of the matrix (written 2026-12-26 20:20 UTC, before the 2048 and 8192 matrices)
4096: degree 6 -9.384, degree 8 -9.404, degree 10 -10.766; direct passes agree to 0.1 %. Forecast: degrees 6 and 8
converge to within 1 % of -9.282 on (4 v8192 - v4096) / 3 (60 % for 6, 45 % for 8), and 2048, 4096, 8192 differ by
ratios of 3 to 5 (40 %). Degree 10 does not converge (65 %).

## F23. Full runs with a matrix eigenvector (written 2026-12-26 20:21 UTC, before the runs)
No shape converged by power iteration. I take the degree-8 eigenvector of the 4096 matrix (the degree the passes' fit
chose; fixed here, before the runs), --ray-k=30 --kend=25 on long_4096 and long_8192, E = 1e-7 and 1e-8. Forecast: I and
K, lobes 1 to 2, within 2 % of its matrix value -9.40 (55 %); all four ratios within 1 % of -9.282 on 8192 (25 %).

## F24. Full runs with the x^6-weight eigenvector (written 2026-12-26 20:42 UTC, before the runs)
F23 score: I and K agree with each other and with the matrix (-9.41 to -9.47 on both grids), not within 1 % of -9.282.
So the ratio follows the shape. Test (a second try, chosen after seeing this): degree 8, weight x^6 (in the first list
of weights), same runs, kinds wpow7 and wpow8. Forecast: lobes 1 to 2 within 0.5 % of its matrix value, -9.287, on both
grids (65 %); all ratios within 1 % of -9.282 (55 %). Either way the two shapes' ratios differ by over 1 % (80 %).

## Scores (written 2026-12-26 20:54 UTC, from check__part_*.txt and check__part_matrix_.txt)
F16 and F18, the bars: B1 (within 1 % from both starts) FAILED, no chain settles (last -8.07 to -8.53). B2 (the two
starts agree to 1 %) FAILED, shapes 2.7 % apart up to sign, growth 5.0 %. B3 (4096 and 8192) met, 0.2 % and 0.4 %, but
of unsettled chains. B4 (E 1e-6 and 1e-7) met. noproj: forecast the same value two passes later, wrong: it never
settles and swings from -25 to +75. noturn: +8.497 against -8.497, the sign flips as forecast.
F22: degree 8 extrapolates to -9.280 (met), degree 6 to -9.43 (missed); change ratios 3.0 and 4.0 (met); degree 10 is
not converged on 8192 (-9.74).
F21: degrees 6 and 8 met; degree 10 also passed, against my 70 %.
F23: I and K agree, but -9.41 to -9.47, not within 1 %.
F24: all three parts met.

## Step 3a (written 2026-12-26 21:17 UTC, before any run on solution 2)

The counting rule, fixed in near_start.py (check --part=spectrum) before solution 2's runs: a mode is an eigenvalue of
the deflated matrix found at N = 7, 8, 9 and 10 on 8192 cells, each within 10% of their mean, under flat weight and
under x^6, the two means within 10%. The symmetry pair comes from its own direct runs. Planted case (solution 1): passed
with one mode; its eigenvalues with Re lambda > 0.3 that are not the mode move with N and weight and go as the grid is
refined.

Runs: data at M = 128, j0 = 53 (solution 1's start phase), cut 1.2,1.4, cells 2048, 4096, 8192; control runs to half a
period first; then basis runs to degree 10 on 4096 and 8192.

Forecasts.
- Control: the distance from solution 2 at Delta/4 steps is larger than solution 1's on the same grid, by up to 10x,
  and falls with the grid at order 1.5 to 2.5. If solution 2 has a second growing mode of mu near 2 to 5 per half
  period, one echo amplifies the grid's error at most like solution 1's leading mode.
- Ray: x_end(k = 8) >= 1.05 with x0 = 1.15. Not known before the control.
- Spectrum: at least one mode of |mu| above 9 (the sphericity of solution 2 is not known to me); total number of
  growing modes 1 to 3. I have not read the other solver's rates.
- Time: data under 2 min each; control 2048/4096/8192 about 1, 3, 8 min; basis runs 22 per grid x 2 grids, on 12
  threads about 4 min for 4096 and 10 min for 8192.

## Floor and counting rule, fixed 2026-12-26 21:24 UTC, before any run on solution 2

F = 4.81: the largest false |mu| of solution 1's table on 8192 cells (flat 4.81, x^6 2.20). The count is stated as
"n modes with |mu| > F; below F not decided". A candidate below F goes into the table marked "not decided", with its
values at N = 7..10, both weights and both grids, and the change from 4096 to 8192 cells. A complex pair needs
|mu_N - mean| <= 0.1 |mean| on the complex mu, for both members. lambda takes the principal branch of ln(-mu); the
neighbor branch (Im lambda shifted by 4 pi / Delta) is in the table too.

Sensitivity test on solution 1's stored matrix, forecast: with a rank-one term planting mu = -1.5, -2, -3, -4, -6 along
two smooth shapes, -6 and -4 are found by the rule for both shapes, -1.5 is not found or merges with a false one, and
the measured floor is at or below F. The image of the shape used to build the term is taken from the other grid, so that
the grid's error on the shape stays in the planted matrix.

Score of the control forecast (21:31 UTC, dist.py): distances larger than solution 1's by 1.9x to 4x on the
same grid (forecast: up to 10x), falling by 3.3 to 3.9 per doubling (order 1.7 to 2.0, forecast 1.5 to 2.5); ray
x_end(8) = 1.0566 (>= 1.05). Added before the basis runs: 2048 cells too, to check solution 2's own order; 70 runs on
12 processes, about 20 min.

## Step 3a, after 22:00 UTC: runs with no forecast
No forecast was written before the passes at 1e-11 (84 runs, 22:09-22:32), the M = 21 runs (22:09-22:51) or the passes at
per-function amplitudes (84 runs, 22:33-22:56). Only the last had a time stated beforehand, in a message: about 25 min; it took 23.

## Step 3b: each growing mode added alone, shapes from the RT shooting solver. Written 23:35 UTC, before any data or pass run

Conversion checked first: solution 1's solved RT state (M 32) gives our p, m at tau0 to 1.1e-11 (rt_shape.py).
F is -exp(lambda Delta / 2). Angle: between the image and the shape in the weight of basis_images (x <= 1, flat), both
with the two symmetry directions taken out.

| Run | lambda | F expected | Forecast F off | Forecast angle, 4096 / 8192 |
| :-- | --: | --: | --: | --: |
| pilot, solution 1, D 20.04 | 2.1108 | -9.28 | < 0.5 % | < 2 / < 0.5 deg |
| solution 2, D 12, mode 1 | 1.3643 | -7.25 | < 4 % | < 6 / < 3 deg |
| solution 2, D 12, mode 2 | 2.0489 | -19.6 | < 2 % | < 3 / < 1 deg |
| solution 2, D 12, mode 3 | 2.8109 | -59.1 | < 2 % | < 2 / < 0.5 deg |
| control: mode 2 shape at rate 2.3 | | | | > 5 deg (FAIL) |
| control: mode 2, m's sign changed | | | | > 30 deg (FAIL) |

Time: data 2 min, control runs on 8192 about 8 min, each pass about as long as a control run.

Score of step 3b (read 00:05 UTC from solver/matter/data/near_start_modes.csv): all inside. Pilot F off 0.008 %, angle 0.018 deg.
Solution 2: F off 0.54 / 0.23 % (mode 1), 0.23 / 0.08 % (mode 2), 0.05 / 0.02 % (mode 3); angle 0.35 / 0.38, 0.07 / 0.06,
0.02 / 0.01 deg; controls 69 and 61 deg. Not forecast: mode 1's angle does not fall from 4096 to 8192 cells.

## Step 4: one parameter tuned at D = 12. Written 00:24 UTC, before any bisection

Seen so far at K = 256 (a coarse scan, pair a, solution 1): the whole slice times 1.05 collapses and times 0.95 disperses;
p = -0.01 gives a black hole, p = -0.008 disperses.

| Run | Forecast |
| :-- | :-- |
| control, solution 1, pair a, K = 1024 | p* between -0.012 and -0.006; half-echo periods within 0.3 % of 2.389189; at least 5 full echoes |
| departure time against ln(1/|p - p*|) | slope within 5 % of gamma = 0.4614 |
| solution 2, pair a | first full echo within 5 % of 2.902559 (the least sure: mode 3 grows 3500-fold in one echo); last two within 0.5 % of 2.389189 |
| negative control (p off by 1e-3) | fewer than two echoes at 2.389 |

Time per bisection on 11 processes: K = 512 4 min, K = 1024 15 min, K = 2048 60 min.

### Score at 00:47 UTC
- Control, K = 512: as forecast (p* = -0.0090614, half echoes within 0.14 % of 2.389189, slope 0.4651 against 0.4614).
- Solution 2, K = 512: not measured. The black hole test gives wrong labels there (a margin cell beyond the end stops
  131 of 134 runs), found after the bisection converged on p = -0.0059765. Stopped as ordered; the forecast stands open.

## Step 4, second test of solution 2. Written 01:23 UTC, before its first run

Runs: h = 1/1024 only, after the h = 1/1024 control on solution 1 passes. Solution 2 + E g + p h, pair a, the same end,
labels and stops. (1) E = 1e-5, (2) E = 0. Ends p = -0.008 and +0.008; an undecided end is doubled once; if it is still
undecided, stop. Bisect to the last digit of p or until a run is undecided.

Forecast: one tuned number cancels one of solution 2's three modes (which one is not known); the rest grow by about 380
or 3500 per echo. With E = 1e-5 the distance to solution 2 after its first full echo is 0.004 to 0.04 from E, plus the
grid's share, and of order 1 before the end of the second echo.

Pass, for E = 1e-5: the first full echo within 2 % of 2.902559; then, after the run has left solution 2, at least two
full echoes within 1 % of 2.389189 with the distance to solution 1 under 0.02. E = 0 must give the same two periods, or
the E run shows nothing. Solution 1 not reached, or a first echo off by more than 2 %, is a fail.

How the words are read (fixed now):
- zeros of Pt(0) are counted from 1; "clean" ones are those the two sides of the last bracket share to 1e-3 of their spacing;
- a full echo is one period, 2 ln((z(k+1) - z(k)) / (z(k+2) - z(k+1))); the first is k = 1. (The five-zero value,
  ln((z3 - z1) / (z5 - z3)), spans two echoes and would include the leaving; it is listed, not graded.)
- the run has left solution 2 at the first zero where its distance to solution 2 exceeds 0.1;
- "two full echoes" are the values at k and k + 2, from five clean zeros after the leaving, both within 1 %, with the
  distance to solution 1 under 0.02 at all five.

### Control at h = 1/1024, scored 02:18 UTC
p* = -0.0090249210068 (forecast: between -0.012 and -0.006, met), half echoes within 0.14 % of 2.389189 (forecast 0.3 %,
met), five full echoes (met), departure slope 0.4635 against 0.4614 (+0.5 %, met). Time 55 min (forecast 15 min, missed).

### Second test, scored 02:20 UTC
Not testable: p = +0.008 and +0.016 are undecided (the arrays halt at the end), so no bisection. E = 0 not run.

## Step 4, third round. Written 02:26 UTC, before its runs

Label: "no deep collapse" = dispersed, or halted with the halt starting within 32 cells of the end (or beyond) and under
0.5 at every cell 32 or more inside. "Undecided" (everything else that is not a black hole) still stops a bisection.
Threshold only if on each side the deep smallest scale of the ten closest runs is under 1/10 of that of the ten runs
nearest 1e4 times farther from p*; else a race.

| Run | forecast |
| :-- | :-- |
| control, solution 1, h = 1/512, rerun | p* = -0.0090614375826 to all digits; 0 labels changed; a threshold |
| planted race, solution 1, h = 1/512, end from r < 1.15 | called a race; its boundary has few echoes |
| solution 2, h = 1/1024, E = 1e-5 | bisection runs; first full echo within 2 % of 2.902559, then 2 full echoes within 1 % of 2.389189 with distance to solution 1 under 0.02 |
| solution 2, E = 0 | the same two periods |

Planted race, chosen 02:50 UTC after single probe runs and before its bisection: end from r = 1.075, ends p = -0.01
(black hole, t = 0.7421) and -0.0096 (halted, 0.469 deep). Forecast: the bisection converges near p = -0.0097 at t about
0.743, and the smallest scale stops falling: called a race. A wider bracket from 0 would stop in a band of shallow runs
near p = -0.012.

## Step 4, solution 2. Written 03:14 UTC, before its runs

Labels and bar as in the note (one change of label over bracket and scan). h = 1/1024, pair a. For E = 1e-5 and then E = 0:
scan 17 values of p from -0.008 to 0.008, then bisect from the first pair of neighbours, counted from -0.008, whose labels
differ. Forecast unchanged: first full echo within 2 % of 2.902559, then two full echoes within 1 % of 2.389189 with the
distance to solution 1 under 0.02; a threshold.
- 04:20 UTC. C_512 rerun (margin filled, x0 = 1.00, K = 512). Time: 15 min. Result: t_end near 0.589, so bar 3 fails against 0.6056 at K = 1024.
- 04:32 UTC. Solution 1 control at step .15 (K = 512). Time: 35 min. Result: threshold, p* within 1e-5 of -0.0090614.
- 05:00 UTC. Scored: control at step .15 took 27 min (said 35): threshold, p* = -0.00906893440878, 7.5e-6 from step .3. As forecast. C_512: unfinished at 04:32, stopped.
- 05:00 UTC. Solution 2 at step .15 (103 p and the bisection to 1e-8). Time: 35 min. Result: not a threshold, s near 4.1e-4 on both sides, the change within 1e-5 of the old p*.
- 05:18 UTC. 13 more runs on the dispersing side (step .15). Time: 10 min. Result: all disperse, s falls towards p* to about 2e-4 and does not reach the 1.9e-5 of the other side; 2m/r there stays under 0.2.
- 05:21 UTC. Scored: 13 more runs took 2 min (said 10): all disperse, 2m/r .077 to .18, s falls to 1.9e-4; the rule then reads threshold (13.5 on this side). Mostly as forecast, but the 13.5-fold fall was not expected.
- 05:21 UTC. Deeper bisection at step .15 to 1e-12. Time: 40 min. Result: two or more echoes within 1 % of 2.389189 with distance to solution 1 under 0.02 in the bh run next to p*.
- 05:46 UTC. Scored: deeper bisection took 25 min (said 40): p* = 0.000187492966, periods 2.379, 2.391, 2.389 with distance to solution 1 at most 0.001. As forecast.
- 05:50 UTC. Scored: the step test ended not decided; the result at step .3 did not survive the smaller step, which was not foreseen.
- 06:01 UTC. A (step .1) and B (h = 1/2048), one script. Time: A 50 min, B 1.7 h, 2.6 h in all. Result: A passes (p* within 1.4e-6, both runs to solution 1); B passes too, with p* lower by 1e-5 to 1e-4.
- 06:31 UTC. Scored: A took 29 min (said 50) and fails condition 1: two round-0 runs 5e-6 and 8e-6 above p* are black holes from next to the end. p* is 8.8e-8 from step .15, s and both paths pass. B not run. Not as forecast.
