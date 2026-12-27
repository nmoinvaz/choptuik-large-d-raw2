# Forecast (written 2026-12-27 17:32 UTC, before the comparison runs)

Machine: dh370, load ~15 on 12 CPUs, so every time is inflated, and Python and Rust are inflated alike.

| run | Python path | fast path, 1 thread | basis |
|---|---|---|---|
| A: 4:64 (solution 1), J 53, Jc 240, bits 483, tol 1e-60, send 12 | 8 to 15 min | 40 to 90 s | check at J 30 took 57 s vs 9 s (-84%) |
| B: 12:64:4, job s4_D11_64k options (J 77, Jc 350, bits 576) | 3 to 5 min | 25 to 50 s | profile: 133 M step mults + 58 M cone mults |
| C: 56:96:7 --points=104, job s7_D56_104k options | 25 to 50 min | 3 to 6 min | M^3 growth of the cone LU |

Prediction: step sizes identical in all three, relative differences of x, eps, p below the bar tol * 1e10 (1e-50, 1e-78, 1e-74), harmonics
identical as doubles, bump of 1e-40 caught in A (bar 1e-50: 1e-40 above it), B and C (bars 1e-78, 1e-74).
Speed gain on one thread: -85% to -92%.

## Timing run (written 18:07 UTC, before it starts)

Cases (send 2, tol and bits of the jobs): 64 points = 12:64:4 (J 77, Jc 350, bits 576); 128 points = 67.2623:128:7 (J 76, Jc 346, bits 572).
Python path once per timing, fast path at 1, 2 and 4 threads, three timings each. All are wall clock from `date`, with the machine loaded.

| case | Python | fast 1 thread | fast 2 | fast 4 |
|---|---|---|---|---|
| 64 points | 150 s | 30 s (-80%) | 20 s (-87%) | 15 s (-90%) |
| 128 points | 900 s | 200 s (-78%) | 120 s | 80 s |

Basis: case B measured python 301 s, fast 60 s for send 12 (-80%); the cone LU is M^3 so 128 points costs 8 times the cone of 64.
The 4-thread rows run after 20:00 UTC (a 3-thread cap before). Step 2 and 4 threads gain less than the ideal, since the Cauchy products
inside one point are serial and only points and LU rows are split.

## Score of the timing run (written 2026-12-27 20:22 UTC)

| case | threads | predicted s | measured mean s | spread (min to max) s | predicted/measured |
|---|---|---|---|---|---|
| 64 points | Python | 150 | 155.7 | 155.3 to 156.4 | 0.96 |
| 64 points | 1 | 30 | 33.4 | 32.7 to 34.3 | 0.90 |
| 64 points | 2 | 20 | 23.2 | 20.9 to 26.3 | 0.86 |
| 64 points | 4 | 15 | 12.8 | 12.5 to 13.1 | 1.17 |
| 128 points | Python | 900 | 1160.0 | 1123.1 to 1198.6 | 0.78 |
| 128 points | 1 | 200 | 240.5 | 235.0 to 251.4 | 0.83 |
| 128 points | 2 | 120 | 176.7 | 173.1 to 180.9 | 0.68 |
| 128 points | 4 | 80 | 87.1 | 84.6 to 90.3 | 0.92 |

The spread is the smallest and largest of three timings on a loaded machine, not an error bar of the mean.
Met: the 1-thread gain of the timing run (-78% to -80% predicted, -79% measured); 4 threads gave more than predicted, 2 threads on 128 points less.
Not met: the line 'Speed gain on one thread: -85% to -92%' of the first forecast; measured -79% at 64 and 128 points, and -75% to -82% in A, B and C (cmp/*.log, final/compare_A.log).
Not met: 'step sizes identical in all three'. At the job's bits, B differs in 106 of 240 step sizes by at most 2e-10 of the step, as much as the Python loop differs from itself 64 bits wider (6.5e-11).

## Gain against the width of the numbers (cmp/scaling.txt, scaling_wide.txt)

Case 12:64:4, J 40, Jc 150, tol 1e-40, send 1, 385 steps, 1 thread each, alternating Python and fast. Widths above 960 bits ran on a scratch build
(`Big<N>` with N up to 32, which needs a longer ln 2 table; the branch's `Big<N>` stops at N = 15, 960 bits).

| bits | limbs | Python s | fast s | change % |
|---|---|---|---|---|
| 256 | 4 | 116 | 12 | -89.3 |
| 384 | 6 | 121 | 19 | -84.3 |
| 576 | 9 | 166 | 34 | -79.4 |
| 768 | 12 | 136 | 50 | -62.8 |
| 960 | 15 | 185 | 101 | -45.4 |
| 1152 | 18 | 176 | 97 | -44.7 |
| 1536 | 24 | 210 | 168 | -19.8 |
| 1792 | 28 | 231 | 226 | -2.2 |

## Forecast for the runs of solutions 1 to 5 at D 200, 300, 500 and the 23 cases near D = 3 that lose 150 digits or more (not started; the task says 22, the rule 0.92 a > 150 holds for 23 rows of the cone data, one of them, solution 10 at D 21, by 0.3 in a)

Rules of the task. points = c Delta (D - 2), x 1.5 below D 20, rounded up to a multiple of 8; digits = 0.92 a + 23; J = 0.88 digits; bits = 3.33 (digits + 85);
Jc/J of the nearest row (same solution, nearest in ln D) of data/cauchy_horizon.csv when that row has J above 70, else 4.5. a = (n/2)/min(1 - g0) from the cone data (forecast/cone_a.csv);
for D 200 to 500 a and Delta are extrapolated from the last six D of each solution (a linearly in D, Delta linearly in 1/D); solution 2's cone data end at D 16.
Steps: ln steps = 0.362 + 1.185 ln M + 0.693 ln D - 0.448 ln J + 0.336 ln send (fit to the 249 table runs of 60 s or more, rms 0.44 in ln, so a factor of 1.6
one-sigma, spread of the fit over runs). Seconds = work x ns per work unit (a power law of the bits, 0.614, rms 0.44 in ln), work = steps (4.04 M J^2 + M^2 J) + 3.5 M Jc^2 + M^3 Jc/3.
The model against the two timing cases: 137 s against 155 s measured (64 points), 1049 s against 1199 s (128 points): 0.88 both.
Fast time = Python time x the ratio of the table above at the same bits (1 thread; the ratio is interpolated in ln bits; beyond 1792 bits it is set to 1, no gain).
Forecast python h and fast h are for one thread on this loaded machine; four threads gave -92% against Python in the 576-bit cases.

| solution | D | a | points | digits | J | Jc | bits | limbs | steps | Python h | fast h | change % | branch binary runs it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 105.6 | 232 | 120 | 106 | 398 | 684 | 11 | 14885 | 39.09 | 11.94 | -69.5 | yes |
| 1 | 300 | 155.7 | 344 | 166 | 147 | 551 | 837 | 14 | 27165 | 235.57 | 103.44 | -56.1 | yes |
| 1 | 500 | 255.8 | 568 | 258 | 228 | 855 | 1144 | 18 | 57624 | 2458.66 | 1359.45 | -44.7 | no |
| 2 | 200 | 72.0 | 128 | 89 | 79 | 356 | 581 | 10 | 8390 | 5.55 | 1.17 | -78.9 | yes |
| 2 | 300 | 99.4 | 184 | 114 | 101 | 454 | 665 | 11 | 15308 | 26.75 | 7.73 | -71.1 | yes |
| 2 | 500 | 154.4 | 288 | 165 | 146 | 657 | 833 | 14 | 31456 | 211.42 | 92.05 | -56.5 | yes |
| 3 | 200 | 103.6 | 200 | 118 | 105 | 472 | 678 | 11 | 12537 | 26.47 | 7.95 | -70.0 | yes |
| 3 | 300 | 144.5 | 296 | 156 | 138 | 621 | 803 | 13 | 23385 | 145.47 | 59.19 | -59.3 | yes |
| 3 | 500 | 226.2 | 480 | 231 | 204 | 918 | 1053 | 17 | 49612 | 1333.15 | 732.5 | -45.1 | no |
| 4 | 200 | 110.0 | 192 | 124 | 110 | 287 | 697 | 11 | 9266 | 20.35 | 6.43 | -68.4 | yes |
| 4 | 300 | 151.0 | 280 | 162 | 143 | 373 | 823 | 13 | 17068 | 105.95 | 45.13 | -57.4 | yes |
| 4 | 500 | 233.0 | 456 | 237 | 209 | 545 | 1074 | 17 | 36581 | 963.98 | 530.45 | -45.0 | no |
| 5 | 200 | 108.7 | 232 | 123 | 109 | 284 | 693 | 11 | 11644 | 32.24 | 10.09 | -68.7 | yes |
| 5 | 300 | 144.5 | 336 | 156 | 138 | 360 | 803 | 13 | 21527 | 158.84 | 64.64 | -59.3 | yes |
| 5 | 500 | 216.0 | 536 | 222 | 196 | 511 | 1022 | 16 | 45601 | 1312.4 | 719.46 | -45.2 | no |
| 4 | 5.18 | 590.6 | 40 | 566 | 499 | 2247 | 2169 | 34 | 50 | 0.93 | 0.93 | 0.0 | no |
| 4 | 5.5 | 586.7 | 40 | 563 | 496 | 2234 | 2157 | 34 | 53 | 0.94 | 0.94 | 0.0 | no |
| 4 | 6.0 | 605.7 | 40 | 580 | 511 | 2301 | 2216 | 35 | 55 | 1.05 | 1.05 | 0.0 | no |
| 4 | 6.6 | 476.5 | 40 | 461 | 406 | 1829 | 1820 | 29 | 65 | 0.67 | 0.67 | 0.0 | no |
| 4 | 7.0 | 367.2 | 40 | 361 | 318 | 1432 | 1485 | 24 | 76 | 0.42 | 0.32 | -22.7 | no |
| 4 | 8.0 | 194.7 | 40 | 202 | 178 | 802 | 957 | 15 | 108 | 0.14 | 0.07 | -45.7 | yes |
| 5 | 6.3342 | 3475.0 | 56 | 3220 | 2834 | 12765 | 11006 | 172 | 39 | 93.39 | 93.39 | 0.0 | no |
| 5 | 6.6 | 2950.8 | 56 | 2738 | 2410 | 10855 | 9400 | 147 | 44 | 65.92 | 65.92 | 0.0 | no |
| 5 | 7.0 | 1859.9 | 56 | 1734 | 1527 | 6878 | 6058 | 95 | 56 | 24.35 | 24.35 | 0.0 | no |
| 5 | 7.5 | 994.9 | 56 | 938 | 826 | 3720 | 3408 | 54 | 77 | 6.53 | 6.53 | 0.0 | no |
| 5 | 8.0 | 595.1 | 56 | 571 | 503 | 2266 | 2183 | 35 | 101 | 2.34 | 2.34 | 0.0 | no |
| 5 | 8.5 | 398.1 | 56 | 389 | 343 | 1545 | 1580 | 25 | 126 | 1.09 | 0.91 | -16.5 | no |
| 5 | 9.0 | 291.5 | 56 | 291 | 257 | 1158 | 1253 | 20 | 149 | 0.62 | 0.39 | -37.4 | no |
| 5 | 10.0 | 185.6 | 56 | 194 | 171 | 770 | 929 | 15 | 192 | 0.3 | 0.16 | -48.0 | yes |
| 6 | 8.0 | 1769.2 | 72 | 1651 | 1453 | 6556 | 5780 | 91 | 85 | 38.52 | 38.52 | 0.0 | no |
| 6 | 8.5 | 981.3 | 72 | 926 | 815 | 3677 | 3367 | 53 | 115 | 11.38 | 11.38 | 0.0 | no |
| 6 | 9.1 | 588.6 | 72 | 565 | 497 | 2242 | 2163 | 34 | 150 | 4.16 | 4.16 | 0.0 | no |
| 6 | 10.0 | 345.4 | 72 | 341 | 300 | 1354 | 1418 | 23 | 201 | 1.57 | 1.15 | -26.7 | no |
| 6 | 11.0 | 231.5 | 72 | 236 | 208 | 938 | 1069 | 17 | 254 | 0.81 | 0.44 | -45.0 | no |
| 6 | 12.0 | 173.8 | 72 | 183 | 161 | 726 | 893 | 14 | 302 | 0.52 | 0.26 | -51.1 | yes |
| 7 | 12.2 | 251.1 | 88 | 254 | 224 | 1008 | 1129 | 18 | 335 | 1.55 | 0.86 | -44.8 | no |
| 7 | 13.2 | 197.1 | 88 | 204 | 180 | 810 | 964 | 16 | 390 | 1.08 | 0.59 | -45.4 | no |
| 10 | 21.0 | 163.3 | 88 | 173 | 153 | 690 | 861 | 14 | 579 | 1.07 | 0.5 | -53.9 | yes |

Totals (hours, one thread): far 15 cases, Python 7076, fast 3752; near D = 3, 23 cases, Python 259, fast 256.

Where the change is 0.0 the fast loop gives no gain (above 1792 bits it was measured as -2% and the branch's Big<N> stops at 960 bits); those cases stay on the Python path.
What each uncertainty is: steps and seconds are fits over the table's runs (rms 0.44 in ln each, so the product is uncertain by a factor of about 2); a and Delta at D 200 to 500 are
extrapolations the cone data do not reach (solution 1 only goes to D 200, the others stop at D 16 to 79); the ratio column is one case (J 40) at J 40, so it is a guess where J is 100 or more.
