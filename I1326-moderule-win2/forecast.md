# Forecast for the mode-count rule (#1326), written 2026-12-31 07:05 UTC, before any run

Inputs read before writing: notes/MODE_TONES.md, mode_tones.py, mode_field.py, LADDER_LAW.md (first 1198 lines), CONNECTION_LAWS.md, B_chain_review16.md, the growing-mode
section and Appendix A of paper/family. Not opened: mode_tones_lead_*.csv, mode_tones_ends.csv and every other table of rates (the summary numbers quoted in
MODE_TONES.md were read).

Notation: lam = L - 2 - (i omega terms), lam' = L - 2 + i omega, u_s = theta0/beta of `mode_tones.py leading`, Lambda = lam' u_s.

## A. The oscillation put back slowly, c_s = c0 + s (c - c0), solutions 2 to 6 (step 2)

1. The number of rates with Re L > 0 (mod 2 i omega) is the same at s = 0 and s = 1 and at every s between, for each solution. No rate crosses Re L = 0 and
   none arrives from left of Re L = 0.
2. The k - 1 tones above the front one move continuously into the k - 1 solved pairs, by at most 0.2 in lam (the averaged miss is up to 0.154).
3. The averaged front pair (two rates, L about 2 - 0.2 +- 0.2 i) meets the real axis or passes near it and ends with the rate L = 2 and one more rate at or
   near L = 2. Confidence lower than for 1 and 2.
4. Constant-c control: no complex pair. Dropping one mode at s = 0.5 is noticed by the count.

## B. The exact condition (step 3)

5. The late coefficients a_n of the formal series at u = 0 give S(lam') = lim a_n / (Gamma(n + lam' - (1 + C'(0))/2) 2^n). Its zeros for the closed-form c0 are the
   tones of `mode_tones.py leading` to 6 digits or better. For constant c0, S = 2^(lam'-1)/(sqrt(pi) Gamma(lam')), zeros at 0, -1, -2, ... only (by hand).
6. The statement "the only finite singularity is at u = -u_s" is not right: G has period i pi in theta, so there are branch points at u = -u_s + i pi n/beta.
   The others are far (about 30 u_s at solution 6) and will not matter at leading order.

## C. The rule (steps 4 to 6)

7. The chain ends where two turning points of c0^2 = 4 lam' u merge (c0^2 = 4 lam' u and (c0^2)' = 4 lam'). By hand, with G(theta) = (2 theta/pi^2) ln^2(8/theta)
   and theta0 -> atanh(0.02752): abs(Lambda*) = 0.17, arg +-65 degrees. So abs(lam') u_s of the top tone is the double turning point's and tends to a constant
   set by the limit shape number, not a universal number. Expected from the computation: abs(Lambda*) between 0.15 and 0.19 for solutions 6, 10, 20, 50, and the
   solved top tone within one step (1.2 in lam') of Lambda*/u_s.
8. The tones are where the integral of (P+ - P-) between the two turning points is i pi times an odd or even number: one tone per integer m, m = 0 at the top.
   The count above the front one comes out k - 1 for k = 6, 10, 20, 50. For every k from 2 to 20: expected from k = 3 up; k = 2 may fail.
9. Positions at solution 20 within 5 % and steps within 3 % of the closed-form c0 list: probability 0.6. The first form (no correction at the double turning
   point) misses the top two tones; a uniform correction is needed.
10. The link: the two solutions of the mode equation at lam' = i omega are the two disturbances of LADDER_LAW.md (same leading exponent, S^(i nu omega) = u^lam'),
    so the period condition is the quantization at one member of the chain (lam' = i omega, L = 2), and the two k are the same whole number. Probability 0.5 that
    the numbers confirm it to better than 0.25 of a step at large k.

## D. Times (this machine, 4 processes of one thread)

Step 2: eigenvalues for solutions 2 to 6 over s: 1 to 3 h. Step 3 (late coefficients, zeros): under 30 min. Steps 4 to 6: 2 to 4 h of work, runs of minutes.
Note, tables, plots, controls: 2 h. Total about 8 h of the 16 h cap.

## E. Run forecast, 2026-12-31 07:25 UTC (after probes of solution 3 at s = 0, 0.5, 1)

`mode_rule.py family` for solutions 2 to 6, s = 0 to 1 in steps of 0.05, floor growth -1.5, 3 processes of one thread: 40 to 90 min.
Seen in the probe, so not a forecast any more: at s = 0 solution 3 has, besides the two tones above the front one, a front pair 1.742 +- 0.044i and a
low pair 0.515 +- 1.908i; at s = 1 the rates 2, 1, 0 stand there. Expected for the others: the same pattern, the k - 1 pairs with growth above 2
unchanged in number at every s.

## F. Score, 2026-12-31 07:48 UTC (solutions 2 to 5 of step 2; solution 6 added below when done)

| item | result |
|---|---|
| 1, same number of rates above growth 0 at every s | **wrong**: it falls by 3; a low pair outside the chain crosses 0 at s = 0.75 to 0.95, one rate on Im L = omega ends at 0 |
| 2, the k - 1 pairs move by at most 0.2 | right (at most 0.14) |
| 3, front pair ends on L = 2 and one more rate near 2 | half: it ends on 2 and on 1, not near 2 |
| 4, controls | right |
| 5, zeros of S are the leading tones to 6 digits | right for solution 3 (9 digits shown) |
| 6, other branch points | right that they exist; nearest at about 20 u_s, not 30 |
| 7, abs(Lambda*) 0.15 to 0.19 | right (0.170 to 0.187); arg 68 to 85 degrees, not 65 |
| 8, one tone per m, k - 1 for k = 2 to 20 | right, k = 2 included |
| 9, positions 5 % and steps 3 % at solution 20 | right (0.83 %, 0.96 %) |
| 10, same whole number to better than 0.25 of a step | right at k = 8 to 20 (0.04 to 0.17); 0.28 at k = 3; numerical only, not derived |
| D, times | far too long: steps 3 to 6 took under 1 h of work, not 2 to 4 h |

## G. The low pair at solutions 6 and 8, 2026-12-31 07:52 UTC

Seen before writing: its path for solutions 2 to 5 (growth at s = 0: 0.36, 0.52, 0.63, 0.73; crosses 0 near s = 0.72, 0.84, 0.90, 0.925; steeply falling as s
nears 1) and the counts of rates for solution 6 up to s = 0.4. Not seen: its growth for solutions 6 and 8 at any s.

1. Growth at s = 0: 0.81 +- 0.03 (6), 0.93 +- 0.07 (8).
2. It is below growth 0 at s = 1 for both. It crosses at s between 0.93 and 0.99 for both. Probability 0.9. The solved spectrum has exactly 2k - 1 growing
   spherical modes up to k = 11, which leaves no room for it at s = 1.
3. Solution 6 passes the tracker (5 pairs followed from s = 0 to 1). Solution 8, on a block J 100, M 19: the 7 pairs are followed, with probability 0.6; the
   upper tones may fail to converge on that block, which would be a truncation and not a mode leaving.
4. Time: about 40 min for solution 8.

## H. The constant c(k) = k + Re nu(i omega), 2026-12-31 07:55 UTC

Seen before writing: c(k) = 1.265, 1.261, 1.253, 1.241, 1.228, 1.215, 1.204 at k = 2, 3, 5, 8, 12, 16, 20, and **1.141 at k = 50** (printed by the prediction run
for solution 50), so 50 is not blind. Not seen: nu(i omega) at k = 100 or 125.

The formula, from the large-omega expansion of the integral (formal):

    c(k) = k - Phi/2pi + 1/8 - 1/(24 pi omega) - pi^2/(4 L^2) - Far,
    Phi = pi L2 + omega ln(2 theta0/omega^2) + arg Gamma(1 + i omega),  L2 = omega^2 G'(theta0)/4,  L = ln(8/z),  (2 z/pi^2) L^2 = 8 theta0/omega,

Far = Im of the far turning point's integrals (G is not 1 there), over 2 pi. The formula misses the seen c by 0.019 to 0.029 for k = 2 to 50.

1. **The limit is not 1.20, and the period condition's closed form alone does not fix it**: c falls through 1.20 near k = 20 and is 1.14 at k = 50.
2. Formula at k = 100: c = 1.086; with the unexplained 0.022 taken off: **c(100) = 1.064 +- 0.01**.
3. At k = 125: formula 1.055; corrected **c(125) = 1.034 +- 0.01**.
4. Bar (0.01 at k = 50 and 100): the formula alone will miss it (0.023 at 50).
5. The drift from 1.26 at k = 2 has the sign: down.

## I. The next order of the closed profile, 2026-12-31 08:01 UTC

Question: does the closed-form c0 with its next order bring the averaged tones to within a mean miss of 0.2 of the averaged equation on the stored center (solutions 6, 10, 15)? Now about 0.9 to 0.7 (figures sent with the request, to be recomputed).

Method: the exact D = infinity recursion from closed-form data y(0, theta) (the pendulum, nothing fitted), at S fixed: (a) "all": at the solution's own omega;
(b) "next": closed + c2/omega^2, c2 read by Richardson from echo frequencies 40 and 80.

1. Control: from the stored state's own y(0, theta) the recursion gives the state's c0 (tones equal to 1e-3). Closed series gives the closed-form lists.
2. "next": mean miss 0.05 to 0.15 at 6, 10, 15: under the bar, p = 0.75.
3. "all": mean miss below 0.1, p = 0.65. Risk: the series from unmatched data diverges and J = 110 to 145 does not converge.
4. Time: under 30 minutes of runs.

## J. Tones with the cut series, 2026-12-31 08:10 UTC

Seen: the 1/omega^2 term from pendulum data matches (stored c0 - closed) omega^2 to about 0.02 in v^2 to v^10 and diverges from v^11 on. It does not exist at the far turning point
(Re S < 0), so the count's integral cannot take it; the averaged eigenvalue solver can take its cut Taylor series. Cut fixed now, from c2 alone: j <= 10 (its smallest term is at j = 11).

1. Closed series: mean miss against the averaged equation 0.7 to 0.9 at solutions 6, 10, 15 (control, figures sent with the request).
2. Closed + pendulum c2 cut at 10: mean miss below 0.2 at 6 (p = 0.5), at 10 (p = 0.4), at 15 (p = 0.3): the tones may need the terms past v^10.
3. The stored c0's own difference cut at 10 does about as well as 2; cut at 40 it is under 0.1.

## K. The correction's integral taken along the real axis, 2026-12-31 08:14 UTC

Seen: forecast J fails (no cut of the Taylor series converges). Deformed path: int from 0 to the far turning point = int along real S to S_m, then to the turning point with c2 held at c2(S_m).
S_m = 3 (the cap limit_center.py already uses). The piece toward the branch point is left out (its integrand is c2/S^2 with c2 ~ S^2 over |S| < 0.1).

1. With c2 = (stored c - closed) omega^2: mean miss against the averaged tones below 0.15 at 6, 10, 15, p = 0.6.
2. With c2 from the hierarchy (nothing from the stored state): mean miss below 0.2 at 6, 10, 15, p = 0.4. On the real axis c2/S^2 is real, so the leading shift of N is imaginary.

## L. Scores of G to K, 2026-12-31 08:47 UTC

| forecast | said | got | verdict |
|---|---|---|---|
| G, solution 6 at s = 0 | low pair growth 0.81 +- 0.03 | 0.818 | holds |
| G, solution 6 crossing | s 0.93 to 0.99, p 0.9 | between 0.95 and 0.97 (truncations differ by 0.009 and 0.024) | holds |
| G, solution 8 | growth 0.93 +- 0.07 at s = 0, below 0 at s = 1 | 0.96 with truncations 0.05 apart; not resolved at any s | not decided |
| G, solution 8 chain followed | p 0.6 | 12 of 14, the top pair lost from s = 0.95 | fails |
| H, c(100), c(125) | 1.064, 1.034, each +- 0.01 | 1.0683, 1.0379 | holds |
| I, control from the stored data | state's c0 again | holds at low powers only: the data's rounding is amplified past v^20 | fails |
| I, next order | mean miss 0.05 to 0.15 | 0.70 to 0.76 | fails |
| J, closed form | mean miss 0.7 to 0.9 | 0.70 to 0.76 by the rule | holds |
| J, series cut at 10, stored difference cut at 40 | below 0.2, below 0.1 | 1.2 and 0.70 at solution 6, matched by nearness | fails |
| K, stored and hierarchy along the real axis | below 0.15 and 0.2 | 0.70 to 0.76, both | fails |
