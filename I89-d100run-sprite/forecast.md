# Forecast (written 2026-12-27 05:45 UTC, before any check run)

Three most likely ways the final run is wrong although each part passed its review:

1. **Seam between parts, wrong quantity or norm.** The defect enters as X'PF (block norm) and (1-P)F weighted by lambda
   in |.|_*; a join that adds the two in the wrong norm, or the (1+a)/1.02 rescale of the defect bound (the ball bound was
   stored for |1 - X'A| <= 0.02, a = 0.0365 now), or the 1+1/lambda^2 -> G^2 factor, can be a factor off. The
   defect's X'' and the block's X' are different float inverses; the bound holds "for every X' with |1-X'A| <= 0.02"
   but a is 0.0365 > 0.02, so the hypothesis of the stored bound is not met as stored. Expect the rescale to be the weak seam.
2. **The fixed assertion.** `1.5*f2 <= 2` -> `f2 <= 2`: whichever of `errors` (block) and `exact_block` (defect) carries the
   1.5 may have been mis-read, so the assertion either hides a factor 1.5 (true need 2.98 > 2 -> bound too small)
   or is right. I guess the author's fix is right but only barely (1.986 vs 2: no slack, 0.7%).
3. **The light cone / period of the zero, not of the centre.** e|c|^2 <= 0.02294 holds at the centre only; zero has no
   l1 bound. The period error 1.2e-15 = (2pi/omega error) from omega range in |.|_* with a factor lambda or ball radius
   weighted differently; the ±1.2e-15 may be using the radius in omega unweighted when |.|_* radius 2.32e-15 (omega is in the block
   so |omega - omega0| <= 2.32e-15, 2pi/omega changes by 2pi/omega^2 * 2.32e-15 = ~... check).

Expected outcome: the join reproduces (Z 0.7635, margin ~32.7) to 3 digits; the light cone closes with huge room (constants ~1e8 << 2e14);
the assertion is right; at least one wording gap (a > 0.02 rescale, "reviewed" claims) and the period's error a
small-digits difference. Probability the claim is wrong: ~10%.
Time: join rewrite 1h, block lower bounds 1h, light cone 1h, rest 1h.

## Forecast for the columns run (written 2026-12-27, before `review_d100_run.py cols`)
Time: 92 powers x (17 + 25) harmonics = 3864 columns at 0.1-0.3 s: 5 to 15 min on 4 processes; no single run over 25 min.
Result: a_dag within 1% of 8.90e7; my a about 1e-7 to 1e-6 (rounding of my own inverse, bound 0.0365); b about 0.54 (section to nu 83, float 0.5447 at 167,
bound 0.5800); c about 0.0707; d about 0.34 to 0.35 (bound 0.3627 on the section). All below their bounds; b and d the closest (within 7% and 3%).

## Score (written 2026-12-27 06:05 UTC)
1. Seam, the (1 + a)/1.02 rescale: wrong guess. It is exact (the bound is linear in 1 + a); the weak seams were elsewhere (pickles and cert.csv have no sha check).
2. The assertion: right. The new one is correct, with 0.7% room (2.979 against 3.0 base units); the old one counted the 1.5 twice.
3. Period and light cone: the period is right (1.1239e-15, quoted 1.2e-15). The cone closes with room 4e11 on rt (guess: large room, right).
Join: reproduced to 10^-6 on every constant (right), margin 32.49 with my K Z2 (guess 3 digits: right for the constants, 1% off in K Z2 by my choice).
Time: the columns took 2 min and the bounds 3 min (guess 5 to 15 and 20); everything else seconds. Values: a_dag, b, c, d reproduced to 10^-10 or better (guess: 1%, 5%, 3% from the bounds; b 1.065, d 1.029, c 1.0000000: right on the order, c was the tightest, not b).
Probability that the claim is wrong, guessed 10%: no fault found.
