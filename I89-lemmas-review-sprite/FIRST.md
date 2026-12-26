# First verdict (steps 3 and 4 done), 2026-12-26 18:27 UTC

Written before the program rows of step 6 were all in; numbers below are from my own code (solver/inner_conv/far_weighted_review.py,
no import of far_weighted*.py) or from arithmetic on the author's CSV.

**May the run at D = 100 use both lemmas as written?**

- **Lemma G: yes, with two corrections to the numbers, not to the lines.** I rederived every line of the table of section 1
  (L1 to L4, L9) and found no centre factor that is a perturbation, no perturbation that is a centre, and no product of two
  perturbations that lost its K. (K enters in |.|_* only through |1|_* = K and in the w-norm lines of L1 and L3a; in the
  majorant of L9 the algebra |.|_* needs no K at all, which the table has right.)
  1. *Wording/minor, K too small:* the K used in the price table (88.55 at J0 90, 44.7 at J0 45; n <= 3 J0 + 40) is not the sup.
     My sup of K(n) over p <= 900, |mu| <= 900 is 89.96 (J0 90, at |n|_1 = 583, not 4 J0) and 45.17 (J0 45). K Z2~ and the net ratios
     rise by about 1.6% and 1.0%. The sup is still not proved (proved: 209).
  2. *Gap:* the norm of the unknown in P7 is |Y|_w + |omega|, but the block program (far_weighted.py `block_report`) uses an l2 norm on
     real coordinates of the mu > 0 half, with omega weighted 1: |Y|_w/sqrt 2 and omega in one l2 sum. a-dagger (block, l2 coordinates) and
     Z2~ (sum norm of true |Y|_w) are not in one norm; converting costs a factor in [0.7, 1.7] on a-dagger K Z2~ (sqrt 3 at most).
     The "3.6 times" and "2.0 times" ratios are uncertain by that factor.
- **Lemma D: the changed form (D1, D2) is right as a reduction; the section-2 numbers that follow from it are not what Lemma E needs.**
  1. *Wrong step (arithmetic), E':* "d <= 0.91, or 0.95 with Lemma C's 0.611" does not follow from the stated rule d <= sqrt(sum tau_j^2).
     With N = 0.518 (computed neighbors), Q = 0.7213 (D2 at nu1 27), C = 0.611 (Lemma C for every high power) the rule gives 1.08 > 1.
     0.95 is sqrt(0.611^2 + 0.72^2): region N left out. At nu1 91 (Q = 0.216) it is 0.83. The number gets larger, so Lemma E's
     b c < (1 - a)(1 - d) is harder than written; nu1 27 cannot close by this rule.
  2. *Gap:* 0.552 is the norm of a finite computed section (2128 columns, harmonics to 27 below p = 91, 13 above), not an operator norm on the
     whole space; 0.611 is the proved bound for the high powers. The verdict line "d is 0.552" should say "on the section".
  3. *Gap:* D2 is a proved reduction (weighted Schur test of an entrywise majorant; I found the kernel symmetric in the shift, so both signs of
     the input share one row sum and no sqrt 2 is needed). The numbers 0.216 and 0.72 are float64 sums over N = 100 powers and |s| <= 100;
     the outputs beyond them and the centre's harmonics beyond 40 are the tails of D3, which are asserted, not computed.
- **Section 4 headline:** the 1.6e-13 at Z 0.7 is the K/sqrt 2 (parity) column, which rests on the unproved sharp K and on an unproved parity
  argument for K. At the weight the run uses (J0 90) the threshold is 6.0e-14 (sharp K 89.96), and with the proved K = 209 it is 2.6e-14 (my `price` command; a-dagger from the CSV).

Later confirmations (same day): my own program reproduces CSV rows K_sharp_nmax600 (89.8934), price K_Z2tilde (30448.5 / 7537.4),
price far_bound (0.611365) and phiabs C, R, sqrt(CR) at nu1 27 (0.71957, 0.72308, 0.72132; J0 45: 0.73931). The Schur bound holds against the
singular value of 552 far-harmonic columns (0.394 against 0.721, both signs of the input). Lemma 9 checks on small exact problems pass
but are loose (ratio 0.07 to 0.2); they cannot see a lost K on a pair, so that claim rests on the derivation.
