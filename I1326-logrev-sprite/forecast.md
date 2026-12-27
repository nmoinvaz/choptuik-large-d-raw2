# Forecast (written 2026-12-26 before running anything; read-only code reading done)

Three most likely ways in which log_colloc.py gives a wrong period although its steps in M and N are small:

1. **A term of the change of variables that converges to the wrong equation.** The tangent check (`check`) compares the Jacobian
   with differences of the program's own residual, so it cannot see a wrong residual. Candidates: a missing or doubled h'(theta) / gamma'(theta)
   in tau = d_theta ln u, the factor rho = d ln U / d ln u in delta and in the integral of E (H/rho), the 2 in 2 Y_u, the cone equation
   (w x_h' = x_h - c with x_h^2 = n h), the d_theta at fixed u = d_theta - tau delta.  Such a fault is smooth, resolution-independent,
   and invisible in M and N.  Expected: my residual on the stored states is at the level of discretization (1e-8 or below) if the terms are right
   and 1e-3 to 1e-1 if one is wrong; I expect they are right (prior 80 %).
2. **Algebraic convergence from the light cone.** Past U = 1 the equations have irregular solutions |U - 1|^p (p about 9). No condition excludes them.
   The polynomial excludes them only up to a truncation error that falls like a power of N, not geometrically. Then the step in N is not a bound:
   with error ~ N^-q the remainder after a step dN is step * N/(q dN), 1.4 to 6 times the step for q 9 to 2. The D 7 row (N step -1.6e-7, the sign
   of the M step opposite) is the weakest.  Expected: the tail of the Chebyshev coefficients in the last piece falls geometrically
   to 1e-15 or lower and there is no algebraic part above 1e-13; the stated errors are within a factor 3 of the truth for rows 12 to 8; D 7 within 10.
3. **A different solution or an under-resolved product.** (a) The numbering: the rows at D 7.5 to 7 have no independent value, only a walk in
   ln(D - 3) from solved states; a hop to the neighbouring solution (3 or 5) with the same period within 1e-3 is not excluded by small steps.
   (b) The angular grid has G = 2M points on a half period, so a cubic product of harmonics up to M, with harmonic 3M, aliases to M. The effect is
   the cube of the top coefficients, which is small only if they have decayed to the 1e-6 level.  Expected: the off-grid residual in theta is
   within a factor 10 of that in U; aliasing is not the largest term.

Other things that I will check and expect to pass: outer-end sign of the characteristic speeds (rate positive at all angles), the constraint
equation that the solver does not impose (vanishes at the residual level), solution 3 at D 6 (4e-11 .. 1e-9 of the RT table).
Prediction for the verdict: the periods are right to a few times their errors; the error of the D 7 row is likely too small by a factor of 2 to 10.

## Forecast for jobA (D 8.5, M 65, N = 92 100 108 116 124 132 from the stored N 116 state), written 2026-12-26 23:38 UTC
Time 8 to 15 min in all (about 1 to 2 min per solve, peak 4.4 GB at N 132). N 116 reproduces 5.447632836344 to 1e-11.
Step N 116 to 124 is of the order of the stored N step (5.7e-9, so 2 to 6e-9); the sequence of steps shrinks with a ratio
0.3 to 0.7 per +8 points (algebraic with exponent about 9 would give 0.55 near N 120). If the ratio is above 0.8 the last step is not a bound.

jobA result (scored 23:48): N 92 to 116 steps +6.5e-8, +7.5e-9, +8.2e-10: ratio 0.11 per +8 points. My forecast of ratio 0.3 to 0.7 was wrong:
the convergence in N is geometric and fast, so the last step is a conservative bound (the error left is about 0.12 times it). N 116 reproduces the stored value to -2e-11 (forecast 1e-11: close).

## Forecast for jobB (D 8.5, N 132, M = 73 65 57 49 41) and jobC (D 7 from the D 7.5 N 132 state, (M,N) = 65/132 65/124 65/116 57/132 57/116 49/132), written 23:50 UTC
jobB: 6 to 10 min, peak 4.4 GB.  Steps in M shrink geometrically with a ratio 0.1 to 0.3 per +8 harmonics, since the coefficients fall that way.
jobC: 10 to 20 min, peak 4.4 GB; the first solve at D 7 may need a damped step.  Expected: Delta(65,132) within 2e-6 of the stored D 7 row 6.908310122774 and
the extrapolation in M and N by the ratios of jobA and jobB lands within 1.6e-7 of it. If it lands further off, the D 7 error is understated.

jobB scored (23:48): D 8.5 N 132, M 41 49 57 65 73: Delta steps +2.2e-5, +5.7e-8, -1.6e-9, -6.5e-11. Ratio per +8 harmonics 0.003, 0.03, 0.04; I forecast 0.1 to 0.3: the fall is faster.
The stored row (5.447632836344) is 8e-11 above the M 73 value: its error 5.7e-9 is a bound about 70 times too large.
jobC (D 7 from one D 7.5 state, start off by 0.59) did not converge in 3 steps (step 0.4, 0.26, 0.23): stopped by me. My forecast of a start within 2e-6 was wrong
(no extrapolation in ln(D-3) from one state). jobD instead uses the program's walk with three states (D 7.5, 8, 8.5): M 57 N 124, then +8 in M and in N (tries 1).
Forecast jobD (written 23:53): 10 to 20 min, peak 4.4 GB; Delta(M 65, N 132) within 3e-6 of the row 6.908310122774; Delta steps shrink by ratio 0.05 to 0.2 per +8 in M and 0.1 to 0.3 per +8 in N.
Forecast jobE (23:55; D 10 then D 12 by the program's walk from the D 7.5, 8, 8.5 states, M 57 N 96, then +8 in M and +12 in N): 12 to 25 min, peak 3 GB.
The D 10 value within 3e-9 of the row 4.588931518346 and D 12 within 3e-9 of 3.881116805972 (the rows' errors are 6.8e-10 and 3.4e-10).
If the start from the extrapolation in ln(D-3) upward (D 8.5 to 10) fails, the walk halves the step and the run is longer.

jobD (walk at D 7 from M 57) failed twice at its coarse M 41 (NOT SOLVED, last step 2e-5): my choice of M was too low for D 7 (the author starts D 7 at M 81). Stopped 00:00. jobD2 instead:
`solve` from the prediction through the three states with u0 auto, (M,N) = 57/124 57/132 57/140 65/140 65/132 65/124 73/132. Forecast (00:00): 15 to 25 min, peak 4.2 GB;
the first solve converges in 8 steps (start off by 1e-2 or less); Delta(73,132) within 5e-7 of the row 6.908310122774; N steps at M 57 shrink by 0.1 to 0.3 per +8 points;
if the N steps at D 7 do not shrink (ratio above 0.5), the row's N step -1.6e-7 is not a bound. jobE2 (D 10, 12) follows as before.

jobD2 diverged (steps 0.26, 1.6, 10; killed 00:02): at D 7 M 57 is too low for the Newton iteration from a predicted start. jobF (written 00:02): D 7.25 at (73,132) from the prediction through
the D 7.5, 8, 8.5 states, then D 7 from that state at (73,132), (65,132), (65,140), (65,148), (57,148), (57,140). Forecast: 20 to 35 min, peak 4.7 GB.
D 7.25 converges in 8 steps from a start off by 1e-3 or less. At D 7: Delta(73,132) within 1e-6 of the row (6.908310122774), the steps in N at M 65 shrink by about 0.1 to 0.3 per +8,
the step in M from 65 to 73 at N 132 is 1e-8 to 1e-7. If instead the N steps are 1e-7 and do not shrink the row's error 1.6e-7 is a bound with no slack.

jobF stopped at its first solve (00:04): D 7.25 at (73,132): "the small system reaches 8e-20 with an error of 8e-26: too little precision" (program's own guard; the margin is 1e6 so 8e-20 against 8e-20 is at the edge).
Not forecast: double-double is at its limit near D 7 for N 132. jobG tries D 7.25 at M 65 with N 132, 140, 124, 148 (first that converges), then D 7 from that state at
(65,132), (65,140), (65,148), (57,148), (57,140). Forecast (00:06): 25 to 40 min; at least one of the D 7.25 sizes passes; D 7 at (65,148) within 3e-6 of 6.908310122774.

jobG scored (00:12): D 7.25 at (65,132) converged (8 steps, start off by 3.9e-4, Delta 6.5991257177): the guess that one of the sizes passes was right (the first, 65/132).
But D 7 from that one state diverged (steps 0.35, 0.12, 0.64): killed. jobH (00:12): D 7 by prediction through three states (D 7.25, 7.5, 8): (65,132) (65,140) (65,148) (57,148) (57,140).
Forecast: first solve converges in 8 steps from a start within 5e-3; 20 to 30 min; Delta(65,148) within 2e-6 of 6.908310122774.

jobH scored (00:25): D 7, M 65: N 132 140 148 = 6.9083033075591, 6.9083111860879, 6.9083104227679 (steps +7.9e-6, -7.6e-7: ratio -0.097, alternating); N 148, M 57: 6.9083172183921 (M step 57 to 65 -6.8e-6).
Forecast was Delta(65,148) within 2e-6 of the row: it is 3.0e-7 above it (right). Forecast ratio 0.1 to 0.3 in N: it is 0.097 (borderline, with a sign change I did not forecast).
jobI (00:26): D 7 at (73,148) from the (65,148) state (peak 5.5 GB, nothing else running), then the D 10, 12 walk. Forecast: (73,148) steps -2e-7 to -7e-7 from (65,148); if it stops with
"too little precision" (the margin was thin at (73,132) at D 7.25) then no M 73 value at D 7 exists under 6 GB. The D 10, 12 walk: 25 min; D 10 within 3e-9 of 4.588931518346.

jobI scored (00:40): D 7 (73,148) converged: 6.9083102767793, 5.0 GB; step from (65,148) -1.46e-7 (forecast -2e-7 to -7e-7: smaller than forecast; ratio 0.02 against my 0.06).
The walk from D 8.5 up: the D 10 start was 0.75 off (the upward extrapolation fails), halved to D 9.2, then D 10 converged: (57,96) 4.5889315183178, (65,96) ...2920, (65,108) ...2681: within 8e-11 of the row (forecast 3e-9: better).
D 12: not forecast: Newton does not converge in n1 at (57,96): eight fresh factorings, Delta wanders by +-7e-10 around 3.88111680(5 to 7). Killed the walk (00:40).
jobJ (00:41): D 12 at (57,72), (57,84), (57,76), (57,84) again from my (57,96) state: forecast: (57,72) = 3.8811168056349 +-3e-10 (the author's), (57,84) = 3.881116805972 +-1e-9 (the row, noisy), 10 min, 2.5 GB.

jobJ scored (00:50): D 12 n1 u0 0.0787, M 57: N 72 3.8811168053110, N 76 ...3229, N 84 ...1498, N 96 ...3122 (earlier): scatter 1.6e-10, no trend. The author's n1 solves at u0 0.0788
(N 72 ...6349, N 84 ...9720) are 3.2e-10 higher at N 72. My forecast (57,72) = 3.8811168056349 +-3e-10 was wrong by 3.2e-10: the value depends on the chart parameters (u0, gamma) at that size.
jobK (00:51): D 12 (57,72) at u0 = 0.0788, 0.0790, 0.0800, 0.0787, 0.0788 from the u0 0.0787 state. Forecast: if the author's 3.8811168056349 comes back at 0.0788, the period depends on u0
at 3e-10 per 1e-4 and the row's error cannot be below that. If every value is 3.88111680531 +-1e-10, the author's number carries a chart or start effect. 5 min.

jobK scored (00:46): D 12 (57,72), u0 0.0788 0.0790 0.0800 0.0787 0.0788: 3.8811168053318, ...3653, ...3650, ...3207, ...3318: the dependence on u0 is 4e-11 and the run reproduces.
Forecast (author's number back at 0.0788) was wrong: the 3.2e-10 offset to the author's 3.8811168056349 is the path (the start state), not u0.
irregular scored: D 8.5, plant 1e-3: Newton returns to the stored period within 1e-12 and the state within 2e-11 (forecast 1e-10: better).
jobL (queued 00:48 after translate): D 8 at M 65, N 108 116 124 132; D 8 at N 124, M 73 65 57 49; D 7.5 at N 148, M 65 57 49.
Forecast: D 8 N-steps shrink by 0.1 per +8 and end at 3e-11 noise by N 124 (the row's N step 9.7e-9 is then 100 times too large); D 8 M steps 57 to 65 about 5e-8, 65 to 73 about -2e-9 (the row's M step -2.4e-9);
D 7.5 M steps 49 to 57 1e-6, 57 to 65 -1e-7 (forecast ratio 0.1), 65 to 73 -1.5e-8 (the row's). 25 min, 4.3 GB.

translate scored (00:52): the program's Jacobian applied to my rows at its nodes gives nonsense for the three D 8.5 states (period shifts -16, +90, -185; real errors +7e-8, +8e-9, ~0):
the rows are longdouble-noise (1e-13 to 1e-11) and J^-1 amplifies by 1e12 to 1e15. Forecast "reproduces +7.4e-8 for N 92" was wrong. Only the cone rows, exact to 1e-18, translate: 6e-22.
Also found by it: my table of the in-band cone residual (1e-11 to 3e-9, "aliasing") was an artifact: the script fitted |r5| instead of r5. Corrected: in-band cone residual 1e-18; the out-of-band part is the same at N 132 and N 148.
jobL restarted 00:53 (alone). 
