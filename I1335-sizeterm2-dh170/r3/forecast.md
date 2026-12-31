# Forecast for #1335 (written 2026-12-30 14:50 UTC, before step 4)

Sign: Re c > 0 at D = 4. Reason: the previous attempt and the one published curve (Re c about 8.5) both point that way, and a growing
two-lobed distortion above D = 3.973 (a subcritical bifurcation) matches the puzzle's picture of an unstable finite-size branch.

Size: |Re c| between 0.3 and 300 in the normalization A = pole-minus-equator difference of phi. I put 8.5 inside a factor 30,
not inside a factor 3. The first-order residual at J = 8 is still 10 to 30 percent, so I expect c to move by a factor 2 or more with J.

Threshold at D = 4: A* = sqrt(0.017385 / Re c); for Re c = 8.5 that is 0.045. I expect A* within a factor 5 of 0.045.

Change of period with |A|^2: no sign forecast; the four published values (-43, -31, -3.6, -8.9) disagree, and I expect mine to match
none of them within 20 percent.


# Forecast for #1335 phase 2, steps 1 and 2 (written 2026-12-30 21:50 UTC, before any phase 2 run)

Step 1 (collocation against size_match.py at the same J, D = 4, J = 6, 8, 10).
- The two agree on the first-order rate to 1e-6 at J = 6 once N is large enough. I expect N about 128 or more at J = 6
  (the first-order table showed algebraic convergence: Re lam 0.0776 at N 24, -0.0078 at N 40, shooting 0.0071).
- c_ell agrees to 1% or better at each of J = 6, 8, 10: probability 0.5. A disagreement of 10% or more at some J:
  probability 0.3. I expect the cause, if any, to lie in the l = 0 (1, 1) piece (the period-shift direction), because
  that piece is the least validated one in the shooting code. A disagreement from the l = 2 and 4 pieces: 0.1.
- Re c_ell at J = 6, 8, 10 is negative and within a factor 3 of -8: probability 0.6 (low J is not converged).
- Controls for the collocation chain: its own mutations (`notie`, `nothird`, `drop11`, `drop20`, `wrong_lambda`) must exit
  1. The amplitude of the a, a/2 check is a = 0.01, fixed from phase 1. If a control is blind at a = 0.01 I run it
  once more at a/2 = 0.005 and report both, by that rule, whatever the second result is.

Step 2 (J table at D = 4, J = 14 to 26, pieces of c).
- J = 18 reproduces +1.46 (same code, same inputs): probability 0.95. The J = 14 and 16 values are not converged and may
  have either sign: positive at one of them 0.5.
- The piece that changes sign between J values is the l = 0 (1, 1) one (0.5), the cubic source alone is stable in J (0.7).
- The J = 24 failure and the J = 18 outlier are one cause: the conditioning of the l = 2 and l = 0 (1, 1) matching
  matrices (smallest singular values 1e-9 and falling with J, the cone-side Taylor series at order ku 36 and the 4 x 4
  Cauchy ring at radius 0.02 being the other candidates). Probability that the test I design names the matrix
  conditioning as the cause: 0.4; the series truncation at ku: 0.25; neither: 0.35.
- Refining ku (28, 36, 44, 52) and the matching point (0.45, 0.55, 0.65) at the J I trust moves Re c by under 2%: 0.6.

## Added 2026-12-30 23:48 UTC, before the runs of steps 2 (J sweep), 3 and the derivative-width test

Facts known at this time (colloc, J = 6, from `cc/gtchk.py`): the four collocated rows of the order 2 solve are met to
1e-13, the constraint rows G and T are not (residual 1.3 to 2.8 against a source of 0.02 to 0.09). Without the traceless
ties the violation is 0.2 to 0.4. So the colloc order 2 solution is wrong, not the check. The Chebyshev coefficients of the
background fields and of the tl source fall as n^-2.5 to n^-3.5 only.

Step 3, the explicit shift unknown. The linear solve of l = 0 (1, 1) at D 3.97 was exact (residual 9e-13, cond 1.6e8), so an
explicit unknown with a phase condition gives the same u to about 1e-8. My forecast: the reformulation does NOT cure the
check (P = 0.8). If the check ratio stays above 1 with the reformulation, the conjecture "the near-null direction is the
cause" is refuted as a cause of the failure of the solve.

New hypothesis H (derivative width): the order 2 check, and the order 3 sources, take y_xx of a solution by a 9-point
stencil on y_x. For a solution of size 1e3 (D 3.97, 3.90 at l = 0 (1, 1), delta = 0.004) a stencil error of 1e-3 is an O(1)
residual. Test: rerun the check with `--dwidth=13` and `--dwidth=17`. If H holds the ratio at D 3.97 falls in proportion
to the stencil error (by more than 10x from 9 to 17); if it does not the ratio stays. P(H explains D 3.97) = 0.3,
P(H explains J = 18 and J = 24) = 0.15. A control: the same test at D 3.95 (passes now) must keep its ratios.

Step 2 table: the J sweep at D 4 (14 to 26) with pieces; my forecast is that the l = 0 (1, 1) piece carries the sign
and its value moves by more than 10% over J = 14 to 22 (P = 0.6).

## Appendix 2 (written 00:45 UTC 31 Dec, after `shiftlin` and before `nullmix`)

Seen already: the residual of u in the rows tt, tr, rr is about 270 times that of the last singular vector w at nu = 0 (all x
and rows alike), while the solved rows (W, trace) are exact; w itself leaves tt, tr, rr unsolved at 1e-2 of its size.

Hypothesis N: the matrix of the solved rows (G, trace, W) has a near-null cluster that holds the physical shift direction and a
solution that violates the unused row (E_tr). The last singular vector mixes them, so u carries a constraint-violating part of
size beta/delta.

Forecast for `nullmix.py` (D 3.97, J 12, K = 4): the best combination has a residual in tt, tr, rr at least 10 times below the
last singular vector's, and a smaller misfit to d phi0 / d tau (P = 0.5). If the residuals of the K vectors are all alike
(no combination below a factor 3), N is refuted (P = 0.3).

Forecast for `shiftfit.py` (written 00:55 UTC, before it runs; D 3.97, J 12): a fit of the full residual of u by the linear residual
of the shift direction w at nu = delta, one complex amplitude, removes at least 90% of the residual's norm (P = 0.55). If it
removes less than 50%, the error of u does not lie along the shift direction (P = 0.25), and a wrong source is the next candidate.

Forecast for the D = 4 sweep (written 00:52 UTC, before J 18 and J 24 have run): the l = 0 (1, 1) order-2 ratio at J 18 differs from
J 20's 3.8e-2 and J 22's 1.8e-2 by more than a factor 1.5 in either direction (P = 0.6); the l = 0 (1, 1) piece of c at J 18 differs from
J 20's (-8.30 - 53.65i) by more than 10% of its size (P = 0.5). J 24 fails the order-2 check in the l = 0 (1, 1) row with a ratio above 0.1
(P = 0.7). The J 14 and J 16 chains pass step 2 (P = 0.5).

Forecast for `rho3.py` (written 00:53 UTC, D = 4, J = 20, order 3 sums at rho = 0.02, 0.01, 0.005): Re c moves by less than 2% of its
value between rho 0.02 and 0.005 (P = 0.6), because |g11 (l = 0)| is about 50 and rho^2 |g| is 0.02 at rho 0.02. If it moves by more than 10%
(P = 0.15), the J spread of c is a ring artefact.

## Event 01:21 UTC: rho3 test stopped
The system's memory fell to 3 GB available (two chains in their order-2 pools plus rho3, 28 of 31 GB used), and Claude Code
reaped two of my wait commands. I stopped `rho3.py` after 26 min with no ρ result. The forecast above (Re c moves < 2%
between ρ 0.02 and 0.005, P 0.6) is **not scored**. The test is rerun when the J 14 and J 16 chains, which are smaller, run.

## Appendix 3 (01:38 UTC): noise amplification of the l = 0 (1, 1) solve at D 4, `drivers/l0noise.py`
Seen before the test: the l = 0 (1, 1) order-2 ratio at x 0.55 is 7.3e-2, 3.3e-2, 1.5e-2 at J 18, 20, 22 and 80 at J 24;
the smallest singular value of the matching matrix is 3.05e-8, 1.54e-8, 7.9e-9, 5.3e-9. The test rebuilds this matrix and
rhs (`sourced0`), adds relative noise eta |M_ij| and eta |rhs_i| (eta 1e-12, 1e-10, 1e-8, a fixed seed), and reports the
relative change of the solution u, and the weight of each of the 6 smallest singular directions in u.
Forecast, fixed now: H1, the J 24 failure is noise amplified by the small singular values. At J 20, eta 1e-10 changes u by
more than 1e-2 relative, and at J 24 by more than 1 (P 0.55). The alternative, systematic truncation of the matrix, shows
as a change below 1e-6 at J 20 for eta 1e-10 (P 0.25). In between: not decided (P 0.2).
No control amplitude is chosen by the outcome: eta values and seed are fixed above. A planted check: eta = 0 changes u by
exactly 0 (a control that must give 0, and a run with eta 1e-1 must change u by order 1).

### Appendix 3 result and the J 24 forecast (01:36 UTC)
J 20 (`l0n/l0noise_D4_J20.log`): eta 1e-12, 1e-10, 1e-8 change u by 1.8e-8, 1.3e-6, 1.2e-4 (a factor of about 1e4); eta 0 gives 0 and
eta 0.1 gives 1.0 (both controls as planned). Forecast H1 (> 1e-2 at eta 1e-10): **missed**. The "below 1e-6" alternative:
**missed** (1.28e-6; in the undecided bin, P 0.2). The solve is stable against noise of 1e-10 at J 20.
Forecast for J 24, same eta, fixed now: du/u at eta 1e-10 is at least 100 times that of J 20 (>= 1.3e-4), P 0.4; between 0.1
and 100 times, P 0.5; below, P 0.1. A factor of 100 or more says the J 24 failure is noise amplification in this solve.

### Appendix 3 result, J 24 (01:41 UTC), and the next test
J 24 (`l0n/l0noise_D4_J24.log`): du/u at eta 1e-12, 1e-10, 1e-8: 6.2e-7, 1.7e-4, 1.5e-2, i.e. 130 times J 20's at eta 1e-10:
forecast "at least 100 times" **hit** (P 0.4). The cause is upstream of the noise: |rhs| is 1657 at J 24 and 1.09 at J 20
and |u| 1.7e3 against 1.4e2, while the node sources of the l = 0 (1, 1) check are identical (3.126 at x 0.2 for J 18 and J 24).
Next test (`drivers/l0src.py`): split rhs into its centre-leg and cone-leg parts and the sources on the nodes and on the
cone circle, J 20 against J 24. Forecast, fixed now: the cone-leg part (Zs, from the circle sources) carries the growth,
the centre-leg part is within a factor 2 of J 20 (P 0.7).

### Appendix 3, l0src result (01:46 UTC) and the next test
`l0n/l0src_D4_J{20,24}.log`: cone-leg end value |Zs| is 0.2391 at both J; centre-leg end value |Zc| is 1.013 at J 20 and
1657 at J 24. The forecast "the cone leg carries the growth" **missed**: the growth is in the centre leg's particular solution.
Sources at x = 0.00483 are 5.6e-2 (J 20) and 7.5e-3 (J 24); at x >= 0.084 they agree.
Next (`drivers/l0cut.py`, J 24 and J 20): |Zc| with (a) the source interpolation width 6, 8, 12, 16; (b) the node sources set
to 0 below x = 0.001, 0.01, 0.05; (c) all sources 0 (control, must give |Zc| = 0).
Forecast, fixed now: (b) at J 24 cutting below x = 0.05 brings |Zc| below 10 (P 0.6), i.e. the small-x sources, amplified along
the centre leg, are the cause; (a) changes |Zc| by less than 10% (P 0.5), i.e. it is not the interpolation.

### Appendix 3, l0cut J 24 result (01:49 UTC)
`l0n/l0cut_D4_J24.log`: |Zc| at widths 6, 8, 12, 16: 1.48e3, 1.66e3, 9.4e2, 5.9e3; sources below x 0.001, 0.01, 0.05 set to 0:
1.66e3, 1.67e3, 4.1e2; all sources 0: 0 (control as planned). Forecast (b) below 10 after the 0.05 cut: **missed** (409).
Forecast (a) change under 10%: **missed** (factor 0.57 to 3.6). So the J 24 centre-leg particular solution is not converged
against the interpolation of sources that agree with J 20's; the amplification is in the centre leg for x >= 0.05.
Next: the same scan at J 20. Forecast, fixed now: |Zc| changes by less than 10% across widths 6 to 16 at J 20 (P 0.6); a change
over a factor 2 (P 0.15) would say J 20 has the same fault with a milder size.

### Appendix 3, l0cut J 20 result (01:55 UTC) and the next test
`l0n/l0cut_D4_J20.log`: |Zc| = 1.0130 at widths 6, 8, 12, 16 and with the sources below x 0.001 and 0.01 cut; 0.982 with the cut at 0.05.
Forecast "changes less than 10%": **hit**. So the centre-leg sourced solve is stable at J 20 and not at J 24.
Next (`drivers/l0blk.py`): the entries of the end value Zc[:, -1] at J 24 and J 20 by block (H1, H2, K, chi, z) and harmonic.
Forecast, fixed now: at J 24 the largest entries sit at the top harmonics, |m| >= J - 2 (P 0.6); in the lowest harmonics
|m| <= 2 (P 0.2); elsewhere (P 0.2).
(In the harmonic labels of the code the metric runs to |m| = 2J, so 'top' means |m| >= 2J - 4, the two highest metric harmonics; fixed before the run.)

### Appendix 3, l0blk result (01:58 UTC)
`l0n/l0blk_D4_J{24,20}.log`: at J 24 the centre-leg end value (|v| 1.66e3) is entirely in the z block at the top odd
harmonics, m = +-35 to +-49 (largest |v_m| 7.3e2 at |m| 49 = 2J + 1); H0, H2 and chi have |v| 25 to 34. At J 20 (|v| 1.01) only
the lowest harmonics are filled (H0 at m 0 to 4, chi and z at |m| 1 to 3, |z_m| <= 0.19). Forecast "top harmonics |m| >= 2J - 4,
P 0.6": **hit**.

## Appendix 4 (02:03 UTC): is the l = 0 solution ambiguous along near-null directions of its matching matrix?
Seen in the logs: the l = 0 (2, 0) order-2 residual ratio at x 0.55 is 3.90e-3, 3.89e-3, 3.89e-3 at J 18, 20, 22, while Re g20_0
is +6.57, -0.03, +0.30 and Re g11_0 is -5.16, -8.30, -8.05. A residual that does not see a change of 6 in a piece says that
the solutions differ by something the residual does not feel. Test (`drivers/svdcut.py`, J 20, D 4, run when a chain has ended,
at most two large jobs): replace the solve of the l = 0 matching matrix by a pseudo-inverse that drops its k smallest
singular directions, k = 0, 2, 4, and report |u_k - u_0| / |u_0| and the l = 0 order-2 residual ratios at x 0.4 and 0.84
(the order-3 sums are not rerun: 30 min each).
Forecast, fixed now: for k = 2 the solution moves by more than 10% (P 0.7) while the (1, 1) residual ratio moves by less than a
factor 1.5 (P 0.45); if the ratio moves by a factor 3 or more (P 0.3) the near-null directions are not free and the ambiguity
reading fails. Control: k = 0 reproduces the ratios of `js/J20.log` (3.8e-2 at x 0.2 ... 3.2e-2 at x 0.84, 4 digits).

## Appendix 5 (02:49 UTC): the centre-leg end value of the l = 0 (1, 1) system at J 18 (l0src, one more job beside svdcut)
Known: |Zc| = 1.013 at J 20, 1657 at J 24. Forecast, fixed now: at J 18 |Zc| is between 0.5 and 5 (P 0.7), so the J 18 outlier
is not the J 24 mechanism; at J 18 the cone-leg end |Zs| is 0.2391 to 3 digits (P 0.8). If |Zc| at J 18 is above 100 (P 0.1) the
two failures share the mechanism.
J 14 finished (02:48): Re c -5.579, l = 0 (1, 1) ratio 0.33; the ratios 0.33, 0.15, 0.073, 0.033, 0.015 at J 14..22 fall by about
2 per step of 2 (forecast of the first phase 2 table: no sign rule, none was written).

## Appendix 5 result (02:50 UTC)
l0src J 18: |Zc| 1.0130, |Zs| 0.23909, |rhs| 1.0855, the same as J 20 to 4 digits: forecast hit (0.5 to 5; Zs 0.2391). The right side of
the l = 0 (1, 1) system is the same at J 18 and 20; the solutions differ, so the J 18 outlier is not the J 24 mechanism.
svdcut J 20 (l0n/svdcut_D4_J20.log, k = singular directions dropped from the l = 0 matching matrix by pseudo-inverse):
k 2: |u - u_0|/|u_0| 0.909 for (2, 0) and 0.049 for (1, 1); k 4: 0.929 and 0.027; the l = 0 residual ratios at x 0.2 to 0.84 change by
less than 1% (3.34e-2 to 3.35e-2 at x 0.55). Forecast: moves by more than 10% (P 0.7) hit for (2, 0), missed for (1, 1) (4.9%);
the ratio moves by less than a factor 1.5 (P 0.45) hit (1.003). Reading: the l = 0 (2, 0) solution has a direction, in the two
smallest singular directions of its matrix, of size 91% of the solution that the residual does not feel.

## Appendix 6 (02:51 UTC): does c feel that direction? svdc3.py, J 20, D 4, the pieces of c with k = 0 (control) and k = 2
Both chains reuse the caches of js20 (orders, static, round, l = 2 and 4 solutions rerun), 3 procs each, two jobs.
Forecast, fixed now: k 0 reproduces Re c -8.2627 and the pieces of js/J20.log to 4 digits (control; P 0.9). With k 2, Re g20_0 moves by
more than 1 in absolute value (P 0.6) and Re c by more than 10% (P 0.55); if Re c moves by less than 1% (P 0.2) the near-null
direction is a gauge direction that the third order does not see, and the J dependence of c then comes from elsewhere.
Rule if the run is not done by 03:15 UTC: stop it and write "not done".

## Appendix 6 result (03:19 UTC)
svdc3 J 20 (l0n/svdc3_D4_J20_k0.log, _k2.log; run 03:17 and 03:19, after my 03:15 stop rule: I let it finish since k 0 had just ended; disclosed).
k 0: reproduces js/J20.log bit for bit (Re c -8.262685349827468; control hit).
k 2: Re g20_0 -0.030 -> +0.333 (change 0.36), Re g11_0 -8.302 -> -8.667 (change -0.36), the two cancel: Re c -8.265499 (change 0.03%), Im c
-53.775 -> -56.214 (4.5%). Forecasts: Re g20_0 moves by more than 1 (P 0.6) MISSED (0.36); Re c moves by more than 10% (P 0.55) MISSED;
Re c moves by less than 1% (P 0.2) HIT. Reading: the two smallest singular directions of the J 20 matrix leave Re c alone (the pieces
trade 0.36 each) and move Im c by 2.4; they do not explain the 9.7 between J 18 and J 20 in Re c, nor the 6.6 in g20_0.
