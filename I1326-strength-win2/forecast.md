# Forecasts (times from date -u)

## Step 1, written 2026-12-29 (before any run of my own)
Known before: dot_slope.csv has a1 of the first pair for k = 2..7, dot_slope_blind_slopes.csv for k = 8.
Expected: dS/dz(0) = 2 Im L0 Im a1 / k rises from -31 (k=2) toward a constant as k grows; k = 2..8 do not lie on a line in 1/omega^2.
Forecast: the limit is between -13 and -17 (guess, from the falling differences of Im a1/k), Im L0 -> 1.
Term split: forecast that the two lop terms (e1 in the E equation) with the background response carry more than half of the limit.
Time: table from CSVs < 1 min; D = infinity pencils to k = 20 about 1 h.
Score at 18:28: term split k = 2, 3: the lop operator term does NOT carry it (+1.73, +1.76); dw does (-27.9, -36.9). Forecast wrong.

## Step 1 runs, 2026-12-29 18:29
k = 4..7 on (80, 21) and k = 8, 9 on (80, 21): about 2-5 min per solution (scaled from 75 s and 122 s at k = 2, 3). Expect uez + pz = 0 and e2 near 1.8 at every k.
Score at 18:40: (80, 21) rows k = 2..9 done in 9 min (forecast 2-5 min each: met). uez + pz = 0 to the truncation at k = 8, 9; e2 stays 1.7-1.8 (forecast 1.8: met).

## Step 1 convergence runs, 2026-12-29 18:41
(100, 25) for k = 4..7, (104, 25) for k = 8..10, two processes: about 4 min per solution, 20 min wall. Expect k <= 7 to move by < 0.2% of Im a1, k = 9 by up to 1%.
Score at 18:52: (100-104, 25) rows take 6-8 min, not 4 (forecast missed). k = 4, 5 move by < 0.001% and k = 8 by 0.09% (forecast < 0.2%: met).

## Higher k, 2026-12-29 18:53
k = 11, 12 at (110, 25), and k = 9, 10 at (104, 25): 6-10 min each. Forecast Im a1 / J = 3.407, 3.395, 3.385, 3.377 for k = 9..12 (trend of k <= 8, +- 0.005).
Score at 19:03: Im a1 / J = 3.4043, 3.3920, 3.3849 for k = 9, 10, 11 (forecast 3.407, 3.395, 3.385 +- 0.005: met). uez + pz is 0.02 at k = 11 (truncation).

## 2026-12-29 19:04
Convergence: k = 10 at (120, 29) against (104, 25): 15 min. Forecast change < 0.05% of Im a1.

## 2026-12-29 19:05, switch driver
Control: solution 2 D 20.4744, lop off, (60, 13), 17 scale steps from the test field: forecast sq 0.472301 (mode_reaction_pairs.csv) to 1e-5, about 10 min.
Score at 19:14: k = 10 at (120, 29) moved Im a1 by 0.079% (forecast < 0.05%: missed).

## 2026-12-29 19:15
Which of J and M moved it: k = 8, 9 at (104, 29), about 7 min each. Forecast: k = 8 moves by < 0.01% from (104, 25), k = 9 by about 0.05% (M, not J).
Score at 19:15: k = 12 at (110, 25) done; it will be redone at M 29.

## 2026-12-29 19:16, lop off, solutions 3 and 4
17 scale steps from the test field at (60, 13), 12 min per D, 36 min per solution, two processes. Forecast: lop off keeps S above 0.3 at all six D (solution 2: 0.47, solved 0.024).
Score at 19:33: k = 8 moved 0.018% (forecast < 0.01%: missed), k = 9 0.042% (forecast 0.05%: met). M, not J: (100, 25) and (104, 25) agree. Solution 2 control: sq 0.472301 (met). Solution 3 D 27.8642 lop off: 0.4782.

## 2026-12-29 19:34
Solution 4 lop off at (80, 13), 17 steps: 30 min per D. (60, 13) follows a root that does not move with the scale. k = 6, 7 at (104, 29): 14 min; Im a1 moves < 0.03% from (80, 21).

## 2026-12-29 19:35
Test of the flat ratio R = Im a1 / (Im L0 * 2 omega1/omega) = 0.936 (k = 6..11): k = 12 and 16 at (120, 29), 10 min each. Forecast R = 0.936 +- 0.002 at both.

## 2026-12-29 19:37, lop and dw only, solutions 3 and 4
Start at the solved value, (60, 17), 2 min per solve, 12 solves. Forecast: none reproduces the solved S to 10%; lop and dw only keeps S within 0.03 of none (solution 2: pz, f1, ze each move S by at most 0.011).
Score at 19:49: solution 3: none reproduces the solved S to 2.2% (forecast 10%: met); lop and dw only is above none by 0.035, 0.031, 0.028 (forecast within 0.03: missed at D 27.8642). Lop off S 0.478, 0.524 at D 27.86, 32.52 (forecast > 0.3: met).

## 2026-12-29 19:49, bigger block
(80, 17) from the end values: forecast S moves by < 0.01 with lop off and by < 0.001 for none and lop_dw. 4 min per solve.

## 2026-12-29 19:58, solution 4 at (80, 17)
(60, 17) is too small for solution 4 (none gives S 3e-5 against 0.0156, no convergence in 14 steps): those four rows are not used. At (80, 17) forecast: none within 10% of solved S.
Score at 20:09: solution 4 D 34.116 none at (80, 17) S 0.0198 against 0.0156 (forecast within 10%: missed, +27%). Peak memory of a (120, 29) run is 6.9 GB, so the lop-off run for solution 4 at D 38.9488, 45.6005 waits for those.
Score at 20:37: (80, 17): none within 1.1% of solved at D 38.9488 and 2.3% at 45.6005; lop off S 0.489 against 0.478 at (60, 13) (forecast < 0.01: missed by 0.001).

## 2026-12-29 20:37, solution 4 lop off, D 38.9488 and 45.6005
(80, 13), 17 steps from the test field, two processes, 30 min. Forecast S 0.75 to 0.85 at scale 1.
Score at 20:48: k = 12 at (120, 29) gives R = 0.9359 (forecast 0.936 +- 0.002: met). k = 16 at (120, 29): not obtained, the background did not converge (|F| 1.7); n16 has J 141.
Score at 21:03: solution 4 lop off at D 38.9488 and 45.6005: S 0.723, 0.707 (forecast 0.75 to 0.85: missed; kept apart).

## 2026-12-29 21:03, last switch solves
Mutation --mutate=sign at solution 3 D 32.5204: S off the solved value by more than 0.003, exit 1. (80, 17) at D 27.8642: none 0.02581, lop_dw within 0.001 of the (60, 17) value plus 0.001. 10 min.

## 2026-12-29 21:03, lop and dw only below the table
Solution 3 at D 24.4812 and solution 4 at D 30.5369, where the full pair is real. Forecast from a line through the two lowest D: a swinging pair still, S near 0.007 (solution 3) and 0.009 (solution 4).
Score at 21:31: solution 3 D 24.4812 lop and dw: a swinging pair, S 0.0295 (forecast 0.007: further from the meeting than a line gives). Solution 4 D 30.5369: the iteration did not converge (step 2e-4 after 14, root 1.936 almost real).

## 2026-12-29 21:31
Solution 4 D 30.5369 lop and dw from two real starts, 8 min each. Forecast: two real roots, near 1.9 and 2.0.
Score at 21:46: k = 14 at (120, 29): dS/dz -20.62, a1 -2.5 - 136.5i, off the sequence, residual 3e-6.

## 2026-12-29 21:46
k = 14 at (110, 29), 15 min. Forecast: if the break is truncation the two blocks differ by more than 1% in Im a1; a converged value would lie near dS/dz -18.9.
Score at 21:51: k = 14 at (110, 29): the background did not converge (|F| 0.5). The state has J 137: the powers, not the harmonics, were short.

## 2026-12-29 21:52
k = 14 at (137, 25), 20 min. Forecast: dS/dz -18.9 +- 0.15 and residual below 1e-7.
Score at 22:02: solution 4 D 30.5369 lop and dw: a real root 1.935937 from 1.936+0.02j (forecast two real roots near 1.9 and 2.0: one found, at 1.94).

## 2026-12-29 22:02
Partner of that root, starts 2.005 and 1.97+0.06i, 16 min. Forecast: a second real root near 2.0.
Score at 22:19: partner root not found (forecast a second real root near 2.0: missed); starts 2.005 and 1.97+0.06i end on 1.93594.

## 2026-12-29 22:20, S/S(infinity) against q = (omega(D)/omega(infinity))^2
A reproduction, not blind: rms 0.0046 (q) and 0.0075 (z) were reported for cubics over solutions 5 to 11. Own data: tracked runs of solutions 2 to 9. Bar, fixed now: on k = 5 to 9 the cubic in q - 1 has rms <= 0.007; the control, omega(infinity) of solution k + 1, has rms >= 0.02 and so fails that bar. Forecast: q rms 0.005, z rms 0.008, within 30%.
Score at 22:21: q rms 0.0035 and z rms 0.0066 on 43 runs of k = 5 to 9 (forecast 0.005, 0.008 within 30%: q is 30% below, z within). Bar rms <= 0.007: met. The control gives 0.0092: it fails the bar, but not the 0.02 forecast for it (missed). Delta/Delta_inf does better than q as the cubic's variable, 0.0023.
Score of 21:52 (k = 14 at (137, 25)), written 22:36: dS/dz -18.903 (forecast -18.9 +- 0.15: met); eigen residual 2e-6 (forecast below 1e-7: missed).
