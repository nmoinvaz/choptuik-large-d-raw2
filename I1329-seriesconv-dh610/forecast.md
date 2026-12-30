# Forecast (#1329), written before each step

## Step 1: prior work (written 2026-12-29 23:3x UTC)
- Baouendi-Goulaouic 1973 is linear. I expect it to cover the model u_ss-type equation with the n^2 gain but not
  our quasilinear, coupled system (two unknowns a, E with ODEs in X).
- Gerard-Tahara and Kichenassamy-Rendall need either x-independent N or first-order x-derivatives carrying a t.
  Ours has d_tau^2 against one power of X. Expect: no theorem applies as written; hypotheses of the nonlinear
  ones could not be read to the letter from free sources, and the note will say so.
- Outcome that would change the plan: a free source stating a nonlinear Fuchsian theorem with two tau-derivatives
  per X-order. None found so far.

## Step 2: hand proof (written before the proof)
- Scale tau-strips, equal-step Cauchy estimates, weights (n+1)^-4. Expect a closing condition of the form
  K >= C(data)/e, so the radius in X = z is rho^2/K0 = O(e rho^2) and shrinks like e as e -> 0.
- Risk: the nonlinear terms (kappa^2, X phi_X^2, E X (S/2-E)) need amplitude smallness for n >= 1, handled by
  1/K on the normalized coefficients. If a closing inequality fails in the numerical check, change the weight
  exponent, not the claim.

## Step 3: numbers (written before the runs)
- cos tau, a0 = 1 at e = 1/2: exact Laurent polynomials in exp(i tau). Observed radius (root test of the sup
  norm) must exceed the proved R by orders of magnitude, since the proof is crude. At e = 0 (gain n only) the
  root test should show growth of ((n!)^(1/n)) type: no radius. Radius should fall roughly like e down to 1/50.

## Scoring (2026-12-30 00:4x UTC)
- Step 1: as forecast. No readable free source states a theorem that covers the coupled system with two tau-derivatives
  per X-order. Hit.
- Step 2: weights (n+1)^-3 and (n+1)^-2 were used, not (n+1)^-4, and the classes are indexed K^(n-1). K*e is roughly
  constant for small e (2.3e4 at e = 1/1000), so K = O(1/e) and R_proved = O(e): as forecast. One closing
  condition's constant was wrong by a factor 2 (81c/(32e) for 81c/(16e)) and was found by re-deriving by hand before
  the first run's results were used; the first run (r1) is void.
- Step 3: the observed radius exceeds the proved one by 5.6e4 to 8.3e5, as forecast ("orders of magnitude").
  Miss: the radius falls with e more slowly than "roughly like e": observed 0.30 at e = 1/2 and 0.0253 at e = 1/50
  (ratio 12 for an e ratio of 25). Miss: at e = 0 the control growth is 1.98 over orders 12 to 24 (not a clean n!^(1/n)
  rate), and the cos data at e = 1/50 grows 1.56 over orders 30 to 60, close to it, so the root test alone does not
  separate the two at that order.
