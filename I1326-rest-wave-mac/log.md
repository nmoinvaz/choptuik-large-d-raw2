# Log: the wave in a rest (started 2026-12-31 19:29 UTC)

## 19:31 UTC, geometry and first forecasts (written before any computation)
Notation: plane (X, T) = (sqrt n ln r, sqrt(2n)|phi|) of a rest, O = origin, d = n h/2, w0 = 2 arcoth s, reversal lines at
rho sinh(eta -+ w0/2) = d, light cone X = -T, v = T e^(w0/2)/d from 1 to e^w0 = (s+1)/(s-1), x = (v - 1)/(e^w0 - 1).
- *Front, by hand:* the core at distance b reverses at eta = asinh(d/b) - w0/2; its outgoing ray X - T = const meets the cone at
  v_c = (1 + sqrt(1 + b^2/d^2))/2, so x_c = (s - 1)(sqrt(1 + b^2/d^2) - 1)/4. With f^ = sqrt(1+b^2/d^2) about the mean rate.
- **Forecast A1.** x_c = 0.19 to 0.23 at every D from 3.2 to 5.5 for solutions 3 and 4: nearly level. The crests move from 0.47 (D 3.6) to
  0.29 (D 5). So NO band follows the front (80 %). What may follow it: the place where the leftover starts to differ from the tails.
- *Sign change, by hand:* T(Omega) -> -1 for fast waves: a wave changes sign at each reversal, while y itself repeats. So the wave that is
  smooth across the reversals is (-1)^j psi, and the allowed turns in half a period are HALF whole numbers: q = 1/2, 3/2, 5/2.
- **Forecast A2a.** On the leftover of wave_exact.csv the set q = 1/2, 3/2, 5/2 (6 numbers) misses less than q = 0, 1, 2, 3 (7 numbers) at D 3.2 to 4.2 (60 %).
- *Scored A2a (19:33 UTC): FAILED.* Half-whole sets do no better than whole ones: median miss at D < 4.25: 0,1,2,3 (7 numbers) 0.116; 1/2,3/2,5/2 (6) 0.178;
  1/4.. 0.176; 3/4.. 0.171; 0,1,2 (5) 0.203. Any shift does as well, so the fits of round 21 say only "smooth", not "whole turns".
  Below D 4.2 all smooth sets miss 15 to 20 %: something sharp is in the leftover. Next: the wave over the whole rest, from core to cone.
## 19:3x UTC (times before 19:42 in this log were guessed), a master equation for the wave through the whole chain (by hand, before the check)
- T(Omega) of PERIOD_CLOSURE.md is that of a potential in time: 1/(transmission) of the barrier sech^2(chi)/4 (what a test field feels on the exact
  reversal) after one Darboux step with u = sqrt(cosh chi)(1 + sinh chi atan(sinh chi)), which adds the state 1/u at Omega = 3i/2 (it moves the reversal). So with
  Psi = (-1)^j r^(n/2) dy: Psi_TT = Psi_XX + (m^2 + sum_j V(chi_j)) Psi, V = sech^2/4 - 2 (ln u)'', smooth through all reversals; chi_j = distance to line j.
- **Forecast A2b.** The linearized field equations meet Psi through one reversal to 1e-6 at n = 1.4, 2, 3 (90 %).
- Gauge-invariant leftover: D = y - Y(chi_f), ln cosh chi_f = -(ln r + s sqrt2 phi) + const, Y = n^2/(n+1-tanh^2) - (n-1). It needs no distance to a line.
- The core's reversal seen as a source in an initial-value problem would grow like I_0(m x proper time), 1e8 over a rest at D 4: the wave must be solved with the
  boost's periodicity as a boundary condition, in modes lambda = mu + i pi(2q+1)/w0.
- *Scored A2b (19:3x UTC (times before 19:42 in this log were guessed)): HELD.* The gauge-invariant leftover D goes from -Psi before to +Psi after the reversal at n = 1.4, 2, 3, K = 1.6, 2.5, 3.3.
  Inside the reversal D = alpha Psi + beta Psi' with alpha odd, beta even, beta(0) ~ 1/(K^2 + s^2/4) (one real pair per K).
- **Error found in solver/newmath/period_closure.py, `seen_zeros` (19:3x UTC (times before 19:42 in this log were guessed)).** It puts O too high in ln r by h/2: on_cone's ln r has mean 0, core.State.lnr has mean
  level - h/2 over [0, 2 pi). Check: distance to the reversal line minus ln cosh chi(y) must be ln 2 = 0.693; it is 0.693 + h/2 there. With -h/2 it is
  0.66 to 0.70 at every depth of solution 4 at D 4, 0.55 to 0.80 elsewhere. So section 3 of PERIOD_CLOSURE.md ("the wave that is seen has another phase",
  -0.28 of a turn per solution, zeros half a turn apart) rests on a shifted plane and has to be redone. The one relation (`rule`) does not use it.
- **Forecast (before the rerun):** with the right O the zeros in mid-rest have the phase of J_(-mu) with a drift per solution below 0.1 of a turn at D 4 (55 %).
- *Scored (19:3x UTC (times before 19:42 in this log were guessed)): HELD.* Outermost zero of the leftover in mid-rest, phase arg H_mu + pi mu in turns: D 4: 0.99, 1.00, 1.01 (solutions 2, 3, 4), D 3.5: 0.98, 0.94.
  No drift of -0.28 per solution any more. New fact, not forecast: the zero sits at phase 0 (mod 1/2), a quarter turn from J_(-mu)'s own zeros.
## Prediction 1, the straight core (written 19:3x UTC (times before 19:42 in this log were guessed), before the look)
- For a core of constant rate kappa the static region carries y - 1 = Phi_kappa(z), z = ln r + |sqrt2 phi|/kappa, known from the self-similar ODE alone.
  Taking kappa = f^ = sqrt(1 + b^2/d^2), or the momentary F, gives the leftover at every point of the rest, the cone too, with nothing fitted.
- **Forecast A2c.** In mid-rest at rho > 0.7 b (near the core) it has the leftover's size within a factor 1.5 and its zeros within 0.1 of a turn (60 %).
  On the cone it gives the size within a factor of 3 but not the phase (60 %), since the cone's points see several rests of the core.
- *Scored A2c (19:52 UTC).* First comparison was off by ln mu in the center's clock (r = (T_u - T_v)/2 near the center gives the offset -ln mu = +1.56; found by a check at xi 0.04).
  With it: near the core HELD (S4 D 4 xi 0.42: solved -2.1e-2, -1.2e-2, +6e-3, +1.9e-2, +2.5e-2; core with the momentary F -1.7e-2, -8e-3, +5e-3, +1.4e-2, +1.8e-2).
  Near the cone better than forecast: shape and signs right too, size low by 1.3 to 3 (xi 0.75: +1.8e-3 / +1.4e-3; xi 0.93: +8.8e-4 / +3.0e-4). With the mean rate f^ the
  zeros are displaced. So the wave IS the outer tail of the core's self-similar field, y - 1 = Phi_F(z), z = ln(r/T_center) at equal field.
## Next, 19:55 UTC: the linear problem with the master equation, boost-periodic, regular at the cone
- March G from the cone's function outward (inward in space) to the circle rho = b1. **Forecast A2d:** the state's own leftover on the circle gives the state's leftover on the cone within
  10 % rms (65 %); with V left out, or V without the sign change, it misses by more than 50 % (60 %).
- **Forecast A2e:** the core's tail Phi_F on the circle, nothing fitted, gives the cone's leftover with correlation above 0.9 and size within 40 % at D 4 (55 %).
- 19:50 UTC: in the open rest the states' leftover obeys 4 psi_pq = m^2 psi (p = T - X, q = T + X) to 1 to 4 % at 16 random points (S4 D 4, 3.5): plane, mass and
  tails are right. The periodic fit through the reversal lines does not close yet (inner miss 15 %); looking for the cause.
- *Scored A2d (19:55 UTC): mixed, FAILED as written.* Carried from rho 0.45..0.7 b to the cone, compared at places 0.27 to 0.72 of the rest: S4 D 5 miss 0.29 to 0.34, corr 0.95; S4 D 4 0.43 (corr 0.93);
  S4 D 3.5 0.64 (0.82); S3 D 4 not determined (the parts near the reversal blow up). Without the potential of the lines: 0.29, 0.57, 0.77. So mid-rest hardly sees the reversals:
  the wave on the cone comes from the core of the SAME rest. (Bar was 10 %.) Cause of the miss: the points next to the lines are nearly free (r^-n growth of a line's shift).
- **Forecast A2f (19:56 UTC), the direct rule on the cone,** delta y = Phi_F(z), z = ln r - ln T_c where the center's field equals the cone's, F the center's rate then, nothing fitted: over all stored states of
  solution 3 and 4 (D 3.2 to 5.5; solution 4 only from 3.225) the correlation with the leftover at places 0.27 to 0.72 is above 0.8 in at least 70 % of the states, the size 0.3 to 0.8 of it; crests within 0.06 of a rest.
  Rivals: F = mean rate f^; Phi with gamma of D + 0.5; time reversed.
- *Scored A2f (19:58 UTC): FAILED.* The direct tail of the momentary core meets the cone only at low D: solution 4 correlation 0.77 to 0.90 and size 0.52 to 0.75 from D 3.225 to 3.5, 0.71 at 3.6, then
  0.5 to 0.6 with size 0.3 (D 3.7 to 4.2), and size 0.03 to 0.04 from D 4.5 up. Solution 3: 0.55 to 0.70 below D 3.6, size under 0.2 above D 4. (24 + 17 states; 6 of 41 above 0.8.)
  The mean rate does worse in 34 of 41. So at low D the wave is the steady tail; higher up something that decays more slowly outward takes over (the core's transient after its reversal?).
- 20:00 UTC, A2e first pass: on the ring 0.45 to 0.85 b the core's tail (momentary F, nothing fitted) against the state's leftover: correlation 0.88 to 1.00 in all 18 cases (6 states), size 0.46 to 0.92.
  Carried to the cone it holds where the inversion is stable (S4 D 5: miss 0.45, corr 0.92, size 1.04; S4 D 4: corr 0.82, size 0.52), and blows up for solution 3: the part of the wave next to
  the reversal lines is not seen by the data. Next: a prior on its size (the wave on the cone is no larger than on the ring, in the scale-free u), the same for all states; tested on planted waves.
- **Forecast A2e':** with that prior, state carried: miss below 0.5 for at least 70 % of the states of solution 4; core carried: corr above 0.8 for at least 60 %.
- *Scored A2e' (20:04 UTC; 8 states so far).* Prior tested: planted waves come back to 0 to 5 % for solution 4, 1 to 45 % for solution 3. From the ring 0.35 to 0.60 b, nothing fitted on the cone:
  state carried: miss 0.29 (S4 D 4), 0.38 (3.5), 0.52 (4.6), 0.33 (5); S3: 0.83, 0.33, 0.33, 0.64 (D 4, 4.7, 5, 3.5); correlations 0.93 to 0.97 for solution 4. In the middle of the rest the curves lie on each other.
  Core carried: correlation 0.88, 0.94, 0.66, 0.75 (S4 D 4, 3.5, 4.6, 5), size 0.47, 0.51, 0.20, 0.13. So the field on the ring already exceeds the steady tail there: the core's transient matters above D 4.
- *Seen (20:0x UTC), not forecast:* the center's rate in a rest is nearly one function of the place l/h in it: at l/h = 0.18, 0.35, 0.53 it is 2.38, 1.88, 1.59 (solution 3) and 2.5, 1.87, 1.53 (solution 4) at D 4;
  at D 5 1.81, 1.49 and 1.79, 1.49 at 0.23, 0.47. So the rate does not settle to a constant in a long rest.
- *Why, by hand:* waves regular at the cone and periodic under the boost are plane waves over complex rapidities beta, psi = (1/2 pi i) int exp(m rho sinh(eta + beta)) g(beta) dbeta from inf - i pi to inf + i pi,
  g(beta + w0) = -e^(nh/2) g(beta), g real for real beta. On the core's straight chord the steady tail r^(n/2) and such a wave fall by the same e^(-nh/2) per rest, and in between their ratio is
  exp(mu [artanh(t/s) - t artanh(1/s)]), t from -1 to 1: only e^(+-0.18) at D 4, solution 4. So waves left by the reversals do not die out against the core within a rest. The steady core is marginal.
- *Scored A1 (20:08 UTC): HELD.* Front of the core's reversal on the cone (with ln 2/(n h) for the center of the reversal): 0.29 to 0.255 for solution 4 from D 3.2 to 5.5, 0.33 to 0.285 for solution 3: level.
  Crests move from 0.37 to 0.22, 0.65 to 0.33 and 0.67 to 0.48. No band follows the front.
- **Forecast A1b (before the look):** what the bands follow is z = ln(r/T_center): along a band z at a zero of the leftover is within 0.35 of a zero of Phi_F there, at D 3.2 to 4.2, solution 4 (60 %).
- *Scored A1b (20:10 UTC): half.* Solution 4: the zeros of the core's tail and of the leftover lie at places 0.28/0.27, 0.62/0.57 (D 3.225), 0.53/0.45 (3.35), 0.32/0.32, 0.75/0.73 (3.7), 0.40/0.44 (5.5);
  extra pairs of zeros are seen from D 3.7 to 4.5. The bands sweep because z in mid-rest falls from 8.0 to 2.7 as D rises from 3.2 to 5.5 while the tail's zeros stay near fixed z.
## Part A3, a reduced closure (20:12 UTC)
- Trial core: rate F = profile(l/h) x scale, profile from solution 3 at the same D; tail Phi_F(z) on the ring; how far is it from a boost-periodic wave regular at the cone? The misfit over (h, A).
- **Forecast A3a:** the misfit has a valley (the one relation) but no separate minimum within 3 % of solution 4's h at D 4 (75 %). A minimum there would be the second relation.
- *Scored A3a (20:05 UTC, clock): HELD, and more negative than forecast.* Misfit 0.07 to 0.17 for the solutions' own cores; for trial (h, A) it rises smoothly with h (D 4: 0.09 at 0.8 h4, 0.15 at h4, 0.3 to 0.6 at 1.15 h4)
  with no minimum at solution 4 and no clear valley. The steady tail's own error, 10 %, hides any selection. No second relation from it.
- **Forecast A3b (before the table), a count from the seen wave:** with the right plane the first zero of the leftover outside the core, at mid-rest (field 0), has [arg H_mu(m rho) + pi mu]/(2 pi) = k + c0(D) with |c0| < 0.12 and
  the same for solutions 3 and 4 within 0.04, D 3.25 to 5.5 (70 %). (Seen already at D 3.5, 4, 5 from the first look.)
## Part B (20:07 UTC by the clock), forecasts before the computation
- Push F_m of harmonic m at the averaged ring (ring_resonance.py's own normal form) at stored states of solutions 3 and 4.
- **B1:** F_m is not the cone wave's part with m turns: F_m / A_m is not constant within 25 % over the pairs m = 1, 2, 3 (80 %).
- **B2:** the core alone makes the push: with the metric of the self-similar solution of the momentary rate F(T) in place of the state's, F_m comes out within 25 % for solution 4 (60 %).
- *Scored A3b (20:09 UTC): HELD from D 3.6 up, FAILED below.* Turns from the cone to the leftover's first zero outside the core, less k: solution 4 -0.149 (3.225), -0.115 (3.5), -0.100 (3.6), -0.073 (3.8), -0.046 (4), -0.023 (4.4),
  -0.016 (4.6 to 5.18), +0.013 (5.5), +0.204 (6); solution 3 -0.070 (3.2), -0.053 (3.5), -0.037 (4), -0.030 (4.4), -0.019 (5), +0.017 (5.4), +0.230 (6). So solution k has k whole turns there, within 0.05 from D 4 to 5.5.
  The next zeros follow half a turn on (-0.57, -1.17). The constant c(D) of the one relation (0.24 to 0.48) is then the turns between that zero and b.
- *Scored part B (20:14 UTC).* **B1 HELD: the wave on the cone does not supply the push.** F_m over the cone wave's part with m turns runs from 144 to 514 (m = 1), 115 to 845 (2), 295 to 3589 (3) for solution 4, D 3.225 to 4;
  F_1 falls from 0.35 to 0.18 there while the wave's part grows from 6.8e-4 to 1.3e-3. **B2 FAILED as written:** the self-similar core of the momentary rate gives the metric function a within 1 to 4 % at depths up to 0.3
  in mid-rest, but not during the reversal, and the reversal's share matters. Split of F_m (reversal window 20 % of the half period / rest), solution 4: m = 1 0.04/0.20, m = 2 0.06/0.09, m = 3 0.07/0.06 (D 3.5).
  So the push is the core's own change of rate in a rest (m = 1) and its reversal (m = 2, 3).
## Part A3, closure with a free rate (20:15 UTC)
- Same misfit, but F(l/h) free (8 numbers, weak prior 0.3 in ln F about solution 3's profile). **Forecast A3c:** misfit(h) at D 4 has local minima within 5 % of h3 = 5.66 and h4 = 7.51 (25 %).
- *Scored A3c (20:17 UTC): FAILED, and this is the answer to A3.* With the rate free (7 numbers), at D 4 EVERY half period from 4.5 to 8.1 has a profile whose tail is a boost-periodic wave regular at the cone within 1.4 to 3.2 %
  (best of 5 starts; mean rates 1.75 to 2.17). No minimum at solutions 3 or 4. Above 8.3 the misfit found is 7 to 23 % (perhaps the search). So the wave's return to the core during a rest leaves the period free;
  what is left out, the reversal of the core itself, must fix it. Same conclusion as PERIOD_CLOSURE.md section 4, now with the wave's full linear problem in it.
- *Idea dropped (by hand):* the leading order for long rests. gamma = ln g is real on the real rapidity axis and must meet the core on an arc that covers only about half of each period w0; the other half is the reversal's
  emission. So the leading order leaves a function free too.
- 20:23 UTC, solver/newmath/rest_wave.py written; all 40 seen states run. *Scored A2e':* state carried: solution 4 miss below 0.5 at 22 of 25 (HELD), correlation 0.886 to 0.987 at every one; solution 3 0.82 to 0.96 from D 4.4 up,
  0.41 to 0.85 below. Core carried: correlation above 0.8 at 14 of 25 states of solution 4 (56 %, MISSED the 60 %): D 3.225 to 4.2 all, size 0.41 to 0.55; above D 4.3 0.57 to 0.75, size 0.36 to 0.11.
- 20:25 UTC, `tail`: on the ring 0.45 to 0.85 b the core's tail has correlation 0.947 to 0.996 with the leftover at all 40 states, size 0.72 to 1.06.
## The rule, written down before the states kept back are opened (20:26 UTC)
1. Near the core the leftover is Phi_F(z) of the momentary rate. 2. From there it goes to the cone by the master equation, repeating under the boost, regular at the cone. 3. Solution k has k turns from the cone to the
   first zero outside the core, plus c0(D).
- **Forecasts, solution 4 at D 3.2, 3.175, 3.15 and solution 5 at D 6, 6.25, 6.5, 7, 7.5:**
  (a) ring: correlation above 0.9 at all 8; size 0.82 +- 0.03 for solution 4, 0.8 to 1.1 for solution 5 (80 %).
  (b) carried to the cone: solution 4 correlation above 0.85 and miss below 0.5 at all three (80 %); solution 5 correlation above 0.85 at three or more of five (60 %).
  (c) turns less k: solution 4 -0.157, -0.165, -0.172 +- 0.015 (75 %); solution 5 at D 6 +0.19 +- 0.04 (from +0.230, +0.204 for solutions 3, 4) (65 %), and rising with D.
- *Scored, the states kept back, one run (20:28 UTC):* (a) HELD: correlation 0.978 to 0.994 at all 8; size 0.82 (solution 4), 1.08 to 1.11 (solution 5; 7.5 is 0.01 above my range).
  (b) solution 4 HELD: correlation 0.935, 0.992, 0.954, miss 0.36, 0.12, 0.31 at D 3.15, 3.175, 3.2. Solution 5 FAILED at all five: the fit does not even meet its own ring (misfit 0.5 to 0.8).
  (c) solution 5 at D 6: +0.189 (forecast +0.19 +- 0.04) HELD, rising to +0.325 and +0.457 at 6.25 and 6.5, no zero above. Solution 4: -0.146, -0.148, -0.144 (forecast -0.157, -0.165, -0.172 +- 0.015): 1 of 3, it levels off.
- *Cause of (b) for solution 5, looked at after the blind run:* the prior on the size of the cone's wave. At mu = 12 a regular wave is far smaller on the ring than on the cone in the variable u, so the prior forbids it.
- *That cause was wrong (20:31 UTC).* All modes of solution 5 grow by the same 1e3 to 1e4 from cone to ring: rounding errors of the start series, multiplied by (R1/R0)^mu with mu = 11 to 12.5 and R0 = 3. The series converges to
  R = 3.9 d (nearest pole of V at chi = 0.985 i). Start at R0 = d instead. This is a numerical repair after the blind run, with nothing fitted; the blind run's own ring misfit had flagged it.
- 20:36 UTC, repaired: R0 = 0.35 of the distance to the nearest pole (lines near by at 3.94 d, line j = 2 at 4 d^2 e^(-2 w0)(1 - e^(-2 w0)))). *Second run of (b), after the repair, same prior:* solution 5 correlation 0.98, 0.96, 0.98 and
  miss 0.24, 0.31, 0.22 at D 6, 6.5, 7.5. The test is no longer blind for solution 5; nothing else was changed. A command `march` is added that would have caught it (Bessel function, and two resolutions).
- **Forecast A2g (20:40 UTC):** above D 4.3 the part the steady tail lacks is made just after the reversal: with the state's leftover only in the first 40 % of the rest on the ring and the core's tail in the rest of it, the wave on the
  cone comes out with correlation above 0.9 and size above 0.6 at D 4.6, 5, 5.3 (60 %); the other way round it stays near the core-only result.
- *Scored A2g (20:32 UTC): 1 of 3 as written, right in direction.* State's leftover only in the first 40 % of the rest: correlation 0.63, 0.87, 0.93, size 0.30, 0.91, 1.08 at D 4.6, 5, 5.3 (solution 5, D 6.5: 0.89, 1.23). Only in the
  last 60 %: 0.71, 0.33, 0.20 and size 0.40, 0.16, 0.10. So from D 5 up the wave on the cone is what the core sends out just after its reversal; below D 4.2 it is mostly the steady tail; between, both.
- 20:32 UTC, `carry` again after the repair: solution 4 correlation 0.886 to 0.989 at all 25, miss 0.20 to 0.52; solution 3 0.90 to 0.96 from D 4.7, 0.60 to 0.90 below. The bar (0.85, solutions 4 and 5) was set after the first run.
- **Forecast A2h (20:39 UTC):** the core's tail taken on a ring closer in (0.60 to 0.85 b), where it is right early in the rest too, and carried to the cone gives the wave above D 4.5: correlation above 0.85 and size 0.6 to 1.3
  at D 4.6, 5, 5.3 (solution 4) and 6, 6.5, 7 (solution 5), at least 4 of 6 (50 %). First look with the older numbers at D 5: 0.92, 1.04.
- *Scored A2h (20:41 UTC): FAILED.* From 0.60 to 0.85 b the core's tail gives correlation 0.24, 0.76, 0.63 (solution 4, D 4.6, 5, 5.3) and 0.86, 0.25, 0.07 (solution 5, D 6, 6.5, 7), size 0.17 to 1.35. The state's own field from there
  fails as well for solution 4 (0.23, 0.66, 0.89): the wave is no longer small there and the way to the cone amplifies it. So above D 4.3 the core's part of the wave is NOT derived from its rate; only the way from the ring to the cone is.
- **The control of A3c does not fail (20:43 UTC).** With the wrong mass (m^2 = 2 for 2 - n/4) the free-rate closure still reaches 0.030 to 0.047 (true mass 0.024 to 0.037). So as run it is too loose to show anything; the assumed error of
  5 % sets the floor. Next: the same as a problem of its own, error 1 % and 11 numbers for the rate; the wrong mass must then be refused, else the test is reported as empty.
- **Forecast A3d:** with 1 % the true mass goes below 0.012 at every h from 4.5 to 8.1, the wrong mass stays above 0.02 (50 %).
- **A second control that does not fail (20:48 UTC):** `carry` with a period 3 % too long keeps correlations of 0.87 to 0.99. So in mid-rest the way from ring to cone hardly knows the period or the reversals: it is the wave equation of
  one rest. The period cannot be read from this wave in mid-rest. The bar needs the size too, and a control on what is really tested (the mass, the distance).
- *Scored A3d (20:55 UTC): HELD in substance.* With the assumed error 1 % and 9 numbers for the rate, D 4: true mass 0.008 to 0.017 at every h from 4.5 to 8.5 (11 values, no isolated minimum); wrong mass 0.030 to 0.037 from h 5.3 up.
  With 0.3 % and 13 numbers 0.005 to 0.008 at h 4.5, 5.7, 6.5, 7.5. (My bar of 0.012 for the true mass is missed at 7 of 11.) So the test can fail, and the rest's own wave problem singles out no period.
- 21:05 UTC, controls of `carry` settled: the wave of one state against the light cone of another D: 0 of 6 pass (correlation -0.78 to +0.71); wrong mass 3 of 6, ring 10 % too far out 4 of 6 pass, so those two exit 1 but are weak.
  With a period 3 % too long in the equation (`--period=1.03`, data transformed consistently now) correlation 0.88 to 0.99 and the same sizes: the wave in mid-rest does not know the period.
- `push`, all states: push over the wave's part m = 1: 16 to 517, m = 2: 11 to 853, m = 3: 16 to 3637.
- 21:11 UTC, finished: notes/REST_WAVE.md, solver/newmath/rest_wave.py, rest_wave.csv, rest_wave_curves.csv, rest_wave.svg on wip/i1326-wave. A last run of count, tail and plane gave the stored rows again. Logs in logs/, scratch scripts in scratch/.
