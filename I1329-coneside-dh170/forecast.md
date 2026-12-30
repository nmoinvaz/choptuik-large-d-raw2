# Forecasts, issue #1329 cone side

Start 2026-12-30 02:12 UTC. Cap 8 h. Each entry is written before its step and scored after.

## Step 1: prior work (written 02:25 UTC)
- Expect: Gundlach 1997 Sec. II and App. A already hold the cone series to second order, with the crossing field and the
  clock function free, the constraint as a first-order ODE for a, and a first-order periodic ODE for the other field.
  RT 2012 have no cone expansion (the cone is inside their function space).
- Score: see REPORT.md.

## Step 2: cone recursion and convergence
- Expect the exponent of the p equation at order k to be kappa_k = (k+1)(1 - gamma) - n/2 with gamma = (n-1)(a_h^2 - 1)
  (hp's `horizon_lus` already uses this), a resonance only when n/(2(k+1)) lies in (0, 1], and a convergence proof by
  weighted-l1 norms with a gain 1/k against one tau derivative, with a geometric loss exp(2B(k+1)) from the oscillating
  part of gamma. Break point: mean(1 - gamma) = 0.
- Bars: exponents 1e-8, constraint 1e-20 at 50 digits.

## Step 3: count
- Expect 2 + 1 free functions against 3 matching conditions, a following from the constraint, Delta against the shift.
- Fredholm index 0 in strip spaces: expect NOT shown (the solution maps lose strip width).

## Step 4: numbers
- (a) test function: constraint residual <= 1e-30 at 50 digits. Solution 1 at D = 4 against the state at x = 0.9: expect
  1e-9 to 1e-11 relative if the harmonics above 20 are cut; at x = 0.7 worse. Radius by root test near 1 to 1.2.
- (b) exponents: agree to 1e-12 or better.
- (c) smallest singular value of the bordered matching Jacobian: expect it to stay O(1e-3 to 1e-1) as the harmonics
  go from 3 to 13, falling slowly. Risk: the center series needs about 70 orders to reach x = 0.5, which may fail in
  double precision (noise growth), so use the middle circle at x = 0.5 and 60 digits.

## Scores (04:10 UTC)
- Step 1: met. Gundlach Sec. II and App. A hold the cone series to second order with the crossing field and the clock free;
  RT 2012 have no cone expansion. Recorded in A_series_cone.md 1.
- Step 2: met. kappa_k = (k+1)(1 - gamma) - n/2 as forecast; the proof goes by scaled weighted majorants with gain 1/k; it
  breaks where mean(1 - gamma) <= 0 or at a resonance. Exponents agree to 0 (bar 1e-8); test-function constraint 3.6e-63
  (bar 1e-20; the forecast "50 digits" was met with room).
- Step 3: met. 2 + 1 free functions against 3 matching conditions, a by the transport of M, Delta against the shift.
  Fredholm index 0 not shown, as forecast.
- Step 4(a): state against series 2.4e-11 at x = 0.9, 1.8e-10 at 0.8, 2.6e-11 at 0.7: inside the forecast 1e-9 to 1e-11.
  Radius forecast "near 1 to 1.2" MISSED: the root test gives about 0.8 in u for the state and 0.12 for the test function.
  A first run at 127 samples failed the constraint (aliasing); the default is 383 samples now.
- Step 4(b): met, 0 difference.
- Step 4(c): forecast O(1e-3 to 1e-1) falling slowly. Smallest bordered value with rows to 3H: 4.75e-3 (H = 3) to 9.5e-4
  (H = 15), so 5% below the lower edge at the last H. Falls like 1/H. No sign of a singular matrix. The weighted rows do
  not give a clean smoothing reading.
