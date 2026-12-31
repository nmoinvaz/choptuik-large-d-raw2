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
