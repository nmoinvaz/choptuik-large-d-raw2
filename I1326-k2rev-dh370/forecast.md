# Forecast for k2rev (written 2027-01-01 18:17 UTC, before any run)

Start 2027-01-01 18:10 UTC, cap 8 h (02:10 UTC).

Predictions (to score afterwards):
1. Term by term, the note's K2 = 2L/rho + 2 c_T L + X2 has every term of D^2F of the hand derivation (a: D^2 Phi,
   b,c: two mixed x-T terms, d: T-T term = x_tt). I expect no missing term, and a toy Galerkin flow with finite
   differences to confirm the structure (dropping the mixed term or the T-T term must exit 1). Probability 75%.
   The one thing I expect to find is that the note adds the rows (sum) where the max norm asks for the max: harmless.
2. Tube: the radius needed is r = 2 S eps about 3e-19 (280 groups) and 1.8e-18 (140 groups), against rho = 3.2e-6 and 5.6e-7.
   I expect the orbit-to-ball step for b to be 1e-13 of the inflation of the profiles (1e-6), i.e. not close to mattering
   (margin at least 1e6), unless some profile entry is below 1e-9 of its neighbors. Probability 70%.
4. The norm conversion: the tube data are in l1_eta* (sup on E_eta* only) while cone_ball starts from sup norm rho on the
   sets xi E of the ellipse of eta_a; I expect a gap of the type "l1_eta* ball is not inside the sup_E_eta_a ball"
   (ratio cosh(n 0.22)/cosh(n 0.215) unbounded). Probability 60% that it is a real gap of the statement and not only of wording.
5. L on E_eta_m: I expect the float value on xi up to xi_m about 1.00x to be 1.2 to 5 times the L of E_eta*, so the closing
   ratio (0.28 to 0.36 at 280 groups) would go to between 0.3 and 1.8 (it fails if the factor on c_T L exceeds about 2.8 to 3.6).
   One part of a float64 chain with ball arithmetic costs 20x to 100x of the float step (my u2 check: a few s per part with
   balls on the 15 links); the worst group (many parts) in under an hour: 50%.
6. The list of factors: S, eps, K2: all three computed in float64, none enclosed; K2's b is enclosed (stored orbit, u2),
   L not, c_D, c_conv computed with closed-form tails, rho computed.
Runs: toy check < 1 min; tube/sensitivity < 10 min; L on xi > 1 for one group 5 to 40 min on one process.
