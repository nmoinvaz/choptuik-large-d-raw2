# Forecasts (written before each run; scored below each)

## Step 1, round r1: R of the first pair, background cut to harmonics |h| <= H (written 2026-12-29 22:58 UTC)

Method: dot_slope's pencil (y, z) with every background series (Y, Z, E, c, uE, W, B, G) multiplied by 1 for |h| <= H and 0 above, in A(e, x0 + e x1); x1 is the solved dx/de, not cut.
H = all, 12, 8, 4, 2, 0. Root of the cut pencil continued from the solved one by lowering the weight of the cut harmonics from 1 to 0.

Forecast:
- H = all reproduces R of pull_strength_terms.csv at the same block to 1e-5 (same code path).
- H = 12 and 8: within 0.003 of all (MODE_REACTION: the pair follows the full one from H = 8 on).
- H = 4: within 0.03. H = 2: within 0.1.
- H = 0 (the echo means only): Im L0 within 0.15 of the solved (MODE_TONES: lam' misses 0.07 to 0.15); R off by 10 to 40%, probably low (the mean carries the omega shift and part of dc0/de, not the reaction).
- So the verdict for step 1 is "H = 0 is far off, H >= 8 carries R". The bar |dR| <= 0.01 at k = 6 to 10 is met by H >= 8 only.
- Time at (J, M) = (80, 21): about 25 min per k on one process, 1.9 GB peak; two processes at once (4 GB budget). Pilot at (60, 17) first: about 5 min.

### Score of r1 (2026-12-30 01:15 UTC), (J, M) = (80, 21), k = 3 to 6 (slopeproof states; k = 8 on the M41 state still running)

| forecast | result | verdict |
|---|---|---|
| H = all reproduces R to 1e-5 | k = 6: Im a1 miss 4.3e-9 relative; k = 3 to 6 within 3.4e-6 of the R of pull_strength_terms.csv at (80, 21); the slopeproof n8 state gives 0.872 against 0.938 (period off by 5e-6), so k = 8 to 10 run on the M41 states | held |
| H = 12, 8 within 0.003 of all | k = 3: 0.0008 (12), 0.020 (8). k = 6: 0.0095 (12), 0.048 (8) | failed for H = 8 and for H = 12 at k = 6 |
| H = 4 within 0.03, H = 2 within 0.1 | k = 6: H = 4 off by 0.29 (R 1.227), H = 2 off by 0.64 (R 0.302); k = 4, 5: H = 2 R 0.12, 0.09 | failed |
| H = 0: R off by 10 to 40%, Im L within 0.15 | R 0.26 to 0.30 (off by 68 to 72%); Im L0 1.23 to 1.35 against 1.10 to 1.15 (off by 0.13 to 0.2) | R failed; Im L at the edge |
| bar met by H >= 8 only | H = 12 misses 0.0095 at k = 6; H = 8 misses 0.05 | not met by H = 8, met by H = 12 at k = 3 to 5 only |
| time 25 min per k | 17 to 39 min per k for the six H (H = 0 about 34 steps) | held |

Lesson: R is not monotone in H. H = 4 overshoots (1.1 to 1.2), H = 2 undershoots. The pull needs harmonics above 12 at k = 6.

## Step 2, round r7: the five e-carrying terms of Im a1 against H, n6, (J, M) = (80, 21) (written 2026-12-30 01:25 UTC)

Terms: dw, uez, pz, e2, e3. At (60, 17) and H = all they are dw -56.37, uez -0.006, pz -0.030, e2 +1.413, e3 0.
Forecast:
- Term sum equals the harmonics' Im a1 to 1e-6 at every H (it did to 3e-10 at (60, 17)).
- dw is the term that moves with H: at H = 0 it is within 40% of its H = all value and carries more than 90% of the change in Im a1. The other four stay within 0.5 in Im a1 at H >= 4.
- The `--mutate=maskres` control fails (nonzero exit).
- Time: about 35 min for six H on one process.

### Score of r7 (2026-12-30 02:26 UTC), n6, (80, 21), Im a1 by term and H

| H | dw | uez | pz | e2 | sum | sum vs harmonics' Im a1 |
|---|---|---|---|---|---|---|
| all | -62.544 | -0.039 | 0.035 | 1.758 | -60.789 | 1.4e-10 |
| 12 | -63.187 | -0.039 | 0.093 | 1.881 | -61.253 | 1.5e-10 |
| 8 | -59.706 | -0.022 | -0.110 | 1.428 | -58.410 | 1.4e-10 |
| 4 | -77.999 | 0.033 | 0.639 | 2.756 | -74.571 | |
| 2 | -27.591 | -0.561 | -1.340 | -0.003 | -29.495 | 7.9e-10 |
| 0 | -30.616 | 0.972 | -0.677 | 11.157 | -19.164 | 7.2e-9 |

| forecast | result | verdict |
|---|---|---|
| term sum equals the harmonics' Im a1 to 1e-6 at every H | worst 7.2e-9 (H = 0) | held |
| dw within 40% of its H = all value at H = 0 and carries over 90% of the change | dw -30.6 against -62.5 (51% off); of the change +41.6 in Im a1, dw carries +31.9 (77%), e2 +9.4 (23%) | failed |
| the other four within 0.5 at H >= 4 | at H = 4 e2 is +1.0 and pz +0.6 off | failed |
| 35 min | 41 min (2461 s) | missed by 17% |

dw's two parts (explicit, background) are 46.2 and -108.8 at H = all and 191 and -222 at H = 0: the cut moves each by far more than their sum.

## Step 1, round r10: k = 2 and the high H of k = 6 (written 2026-12-30 03:21 UTC)

- k = 2 at (70, 21), H = all, 12, 8, 4, 2, 0 (slopeproof state): H = all within 3e-4 of 0.9742 (block (70, 21) as in pull_strength_terms.csv). H = 12 within 0.01 of all; H = 4, 2, 0 as at k = 3 to 6 (R far off, 0.1 to 1.2). Time about 40 min.
- k = 6 at (80, 21), H = 16, 20, 24: the miss of R against H = all falls below 0.005 by H = 20 (the miss at H = 12 is 0.0095, at 8 it is 0.048). R is not monotone in H, so one of the three may overshoot all by 0.005. About 12 min each.
- Memory: two processes, 3.2 GB at most.

## Step 1, round r11: the continuation bar at 0.01 instead of 0.04, k = 6 at (80, 21) (written 2026-12-30 03:40 UTC)

The bar TOL (0.04, first value 0.02) accepts a step when the cut root lands within TOL of its secant prediction. It guards against following another root. Rows made with 0.04: k = 3 to 10 (r4, r6, r9, r10hi; r3's n6 H = 0 and 8 with 0.02). r11 reruns k = 6 H = 0, 2, 4, 8, 12 with `--tol=0.01`.
Forecast:
- Every row gives the same root: |dIm L0| < 1e-8 and |dR| < 1e-6 against the 0.04 rows (the end of a continuation is the root of the cut pencil at t = 0, so only a jump to another root changes it).
- Steps: H = 0 needs at least 60 (about 34 at 0.04); H = 2 at least 25 (17), H = 4 at least 10 (6).
- Time: H = 0 about 40 min, the other four about 25 min together, two processes (3.8 GB).

### Score of r10 (2026-12-30 03:44 UTC)

| forecast | result | verdict |
|---|---|---|
| k = 2, H = all within 3e-4 of 0.9742 | 0.97422 (miss 2e-5) | held |
| k = 2, H = 12 within 0.01 of all | 0.97421 (miss 1e-5) | held |
| k = 2, H = 4, 2, 0 far off, 0.1 to 1.2 | H = 4: 0.909 (-0.065), H = 2: 0.930 (-0.044), H = 0: 0.317 (-0.657) | failed for H = 4 and 2: close to R at k = 2, unlike k = 3 to 6 |
| k = 2 time about 40 min | 1375 s (23 min) | missed by -43% |
| k = 6, miss against all below 0.005 by H = 20 | H = 16: -0.0009, H = 20: -0.0007, H = 24: 0 (equal to all in every printed digit) | held |
| one of the three may overshoot all by 0.005 | none overshoots (all three below all) | not seen |
| about 12 min each | 402, 283, 287 s (each H after the first about 5 min) | missed by -60% |

R against H is monotone at k = 2 in the sense that H = 8 and above sit within 0.002 of all, and H = 4, 2 are within 0.07. At k = 6 H = 4 overshoots to 1.227.

## Round r9 (k = 10 on the M 41 state, block (96, 23)), no forecast was written for it

The file holds no forecast of r2 to r6, r8 or r9 (rounds run before r7 that were not written here; the handover said the file held them). Scored here without a forecast, so nothing about r9 counts as a held forecast: H = all 0.93738, 12 0.93043, 8 0.96404, 4 0.38833 (pull_strength.csv R at (104, 29): 0.93615). H = 2 and 0 not run at k = 10.

### Note on r11 (2026-12-30 03:46 UTC)

The lane for H = 2, 4, 8, 12 was stopped after 2 min (memory for the root check below); only the H = 0 lane of r11 runs. The forecast for the other four H stays unscored until they are rerun.

## Step 1, round r12: which root is the first pair at H = 0, k = 6 at (60, 17) (written 2026-12-30 03:46 UTC)

The continuation of `harmonics` ends at H = 0 on 0.101 + 1.228i (k = 6, (80, 21)), with Re L two below the solved 2.10. The averaged tone of MODE_TONES (mode_tones_table.csv, k = 6, dot 1) is 2.1426 + 1.1678i (growth_averaged, freq_averaged - omega). `pull_average.py roots` finds the root of the H = 0 pencil next to a shift by inverse iteration, with no continuation. Shifts: 2.1426,1.1678 (the averaged tone), 2.1018,1.0982 (solved), 0.101,1.228 (the continued end).
Forecast:
- The shift at the averaged tone converges to a root within 0.05 of it (the mean-only operator has the families uncoupled, so every family has a root near the MODE_TONES tone) with residual below 1e-8.
- R at that root differs from the continued R (0.264) by more than 0.1: I expect the continuation ended on a different root, and the H = 0 R of r1 to r10 belongs to it.
- The shift at 0.101,1.228 stays at the continued end (residual below 1e-8).
- Time 6 min, one process, 0.8 GB.

### Score of r12 (2026-12-30 03:50 UTC)

Run as written (inverse iteration at three shifts, (60, 17), log in r12_void_inverse_iteration, void: its csv was deleted by a rm of one file). The shifts at 2.1426+1.1678i and 2.1018+1.0982i did not converge (residual 3.1, 0.83); the shift at 0.101+1.228i stayed at 0.1025+1.2277i (residual 2.6e-13, R 0.193 at this block). So the forecast "converges to a root within 0.05 of the averaged tone" failed for the method, not for the physics: inverse iteration at one shift does not find the nearest root when the roots are dense. Replaced by shift-and-invert Arnoldi, round r13.

## Step 1, round r13: the roots of the H = 0 pencil near the first pair, k = 6 at (60, 17) (written 2026-12-30 03:50 UTC)

`pull_average.py roots` now lists the 8 roots nearest each shift (Arnoldi) and gives L, residual, Im a1, R of those within 0.5.
Run 1 (control): H = all, shift 2.1018,1.0982. Run 2: H = 0, shifts 2.1426,1.1678 (the averaged tone) and 0.101,1.228 (the continued end).
Forecast:
- Control: the nearest root is 2.10243257+1.09779549i to 1e-6, residual below 1e-8 (the root of r8's check at this block); a control that does not find it voids the run.
- H = 0 near the averaged tone: a root within 0.1 of 2.1426+1.1678i with residual below 1e-8, and its R between 0.2 and 0.5 (the continued end has 0.193 here).
- The shift 0.101,1.228 returns the continued end 0.1025+1.2277i as one of the 8 nearest.
- Time 4 min, one process, 0.9 GB.

### Score of r13 (2026-12-30 03:52 UTC)

| forecast | result | verdict |
|---|---|---|
| control: nearest root 2.10243257+1.09779549i to 1e-6, residual below 1e-8 | 2.102432573+1.097795493i, residual 1.3e-12 (R 0.851 at this block, not converged: 0.938 at (80, 21)) | held |
| H = 0: a root within 0.1 of 2.1426+1.1678i, R 0.2 to 0.5 | none: the 8 nearest roots are 0.6261+2.3607i, 0.1025+1.2277i, 1.1646+3.4927i, -0.2598 +- 0.0260i, 0.1025-1.2277i, 1.7063+4.6256i, -0.7573+3.1105i. The nearest is 1.5 away. | failed |
| shift 0.101,1.228 returns the continued end | 0.1025+1.2277i, residual 4.3e-13, R 0.193 | held |
| time 4 min | 100 s | missed by -58% |

The mean-only pencil has no root near the first pair (growth 2.1); the only root that the continuation can have followed is 0.1025+1.2277i, with growth 0.10. R at H = 0 is 0.193 at (60, 17) and 0.264 at (80, 21): not converged in the block.

## Step 1, round r14: block dependence of the H = 0 root, k = 6 (written 2026-12-30 03:53 UTC)

`roots` with shift 0.10,1.23, H = 0, blocks (50, 15), (60, 17), (70, 19), (80, 21), no continuation.
Forecast:
- (80, 21) returns 0.101084836+1.228388103i and R 0.26441 to 1e-4 (the continued end of r3).
- R moves by more than 0.03 between (50, 15) and (80, 21) (the (60, 17) value is 0.193), rising with the block; Im L moves by more than 0.01.
- Time 3 min per block, one process at a time (one other process runs).

### Score of r14 (2026-12-30 03:58 UTC)

| forecast | result | verdict |
|---|---|---|
| (80, 21) gives 0.101084836+1.228388103i and R 0.26441 to 1e-4 | 0.101084836+1.228388103i, R 0.26441 | held |
| R moves by more than 0.03 between (50, 15) and (80, 21), rising | (50, 15): the background does not converge (|F| 0.91), no row. (60, 17) 0.19322, (70, 19) 0.26328, (80, 21) 0.26441: +0.071 from 60 to 80, but 0.0011 from 70 to 80 | held for (60, 17) to (80, 21); (50, 15) not a block of this state |
| Im L moves by more than 0.01 | 1.22765, 1.22874, 1.22839: 0.0011 | failed |
| 3 min per block | 29 to 102 s | held |

R at H = 0 is converged in the block to 0.0011 between (70, 19) and (80, 21). Its value, 0.264, is not a block effect.

### r11 restart (2026-12-30 03:58 UTC)

The lane for H = 2, 4, 8, 12 of r11 is started again (the first try, stopped after 2 min, is r11/stopped_H2-12_first_try.log). The r11 forecast above stands for it.

## Step 1, round r15: pairs 2 to 4 of k = 6 at (80, 21) (written 2026-12-30 03:59 UTC)

Pairs from pull_strength_dots.csv: 2.671162+2.167226i (R 0.6872), 3.223844+3.242479i (0.6079), 3.778896+4.327362i (0.5604). `harmonics --guess=RE,IM --H=all,12,8,0 --tol=0.02` for each; the start is the stored root, matched by L.
Forecast:
- H = all: R within 0.02 of the stored value of each pair (the block (80, 21) against the stored block; k = 6 pair 1 differs by 0.0003).
- H = 12: within 0.05 of all; H = 8 within 0.1.
- H = 0: the end of the continuation has growth below 1 (as pair 1), R below 0.5 for each, and the order 0.69 > 0.61 > 0.56 is not reproduced (the three R(0) lie within 0.1 of each other or in another order). So the average does not give the pairs either.
- Time about 28 min per pair on one process (1.9 GB); started when an r11 lane ends (two processes at most).

### Score of r11 (2026-12-30 04:32 UTC)

H = 0 ran 03:40 to 04:08 UTC (28 min); H = 2, 4, 8, 12 ran 03:58 to 04:31 UTC (33 min together, beside r15's pair 2).

| H | steps at 0.04 | steps at 0.01 | forecast steps at 0.01 | Im L0 at 0.01 − 0.04 | R at 0.01 − 0.04 |
|---|---|---|---|---|---|
| 0 | 34 | 42 | 60 or more | 0 (9 digits) | 0 (5 digits) |
| 2 | 17 | 24 | 25 or more | 0 | 0 |
| 4 | 6 | 7 | 10 or more | 0 | 0 |
| 8 | 6 | 6 | | 0 | 0 |
| 12 | 6 | 6 | | 0 | 0 |

- Same root: held (every L0 and a1 equal to the printed 9 digits; |dIm L0| < 1e-8, |dR| < 1e-6 as forecast).
- Steps: failed for all three (42 against 60, 24 against 25, 7 against 10); the bar at 0.01 costs 8, 7 and 1 steps, not 26, 8 and 4.
- Time: H = 0 28 min against 40 (held, faster); the rest 33 min against 25 (missed, two processes ran beside it).
- The first value of the bar (0.02, commit 3db18f1e2) was not rerun; 0.01 is the smaller bar and gives the same roots.

## Step 1, round r16: k = 10 at H = 2 and 0, block (96, 23) (written 2026-12-30 04:36 UTC)

State in/law/x/cnt2/n10.txt (sha cc20bbbf95ef337c; the slopeproof n10.txt, sha ca02d9e1, is another state), `harmonics --H=2,0 --tol=0.04`, started when pair 2 of r15 ends.
Forecast:
- H = 0: R 0.25 +- 0.01 (k = 6 to 9 give 0.2552 to 0.2644 falling to 0.2505 at k = 8, so 0.25 to 0.26), Im L0 about 1.23 to 1.25.
- H = 2: R 0.40 to 0.50 (k = 7 to 9 rise 0.37, 0.39, 0.41), Im L0 above 1.5.
- Time 35 min and 2.2 GB for the two (bigger block than k = 6).

r16 stopped at 04:36 UTC after 2 min: with pairs 2 and 3 running, the three processes held 3.85 GB, at the 4 GB cap. It is started again when a pair ends. The forecast above stands.

### Score of r15 (2026-12-30 05:46 UTC)

Pairs 2 to 4 of k = 6 at (80, 21); times 04:08 to 04:43, 04:31 to 05:06, 05:06 to 05:45 (35, 35, 39 min, two or three processes at once; forecast 28 min per pair).

| pair | R(all) | stored R | R(12) | R(8) | R(0) | L0 at H = 0 |
|---|---|---|---|---|---|---|
| 2 | 0.68732 | 0.68717 | 0.68705 | 0.68696 | 0.35934 | 0.6239 + 2.3610i |
| 3 | 0.60800 | 0.60789 | 0.60848 | 0.61046 | 0.38261 | 1.1627 + 3.4928i |
| 4 | 0.56047 | 0.56043 | 0.56015 | 0.56009 | 0.38908 | 1.7047 + 4.6260i |

- H = all within 0.02 of stored: held (largest miss 1.5e-4).
- H = 12 within 0.05 of all: held (4.8e-4 at most). H = 8 within 0.1: held (2.5e-3 at most).
- H = 0: growth below 1 at pair 1 and 2 only: pair 3 has growth 1.16 and pair 4 1.70, a miss. R below 0.5 for each: held. The order 0.69 > 0.61 > 0.56 is not reproduced: held, and the order of R(0) is reversed (0.359 < 0.383 < 0.389), which was not forecast.
- Time: failed (35 to 39 min against 28).

### Score of r16 H = 2 (2026-12-30 05:46 UTC)

k = 10 H = 2 (17 steps): R 0.40414 (forecast 0.40 to 0.50: held), Im L0 1.7081 (forecast above 1.5: held). H = 0 is still running.

### Score of r16 H = 0 (2026-12-30 05:57 UTC)

k = 10 H = 0, (96, 23): 24 steps, R 0.23817 (forecast 0.25 +- 0.01: missed by 0.002 outside), Im L0 1.1527 (forecast 1.23 to 1.25: failed; the H = 0 root here is 0.1116 + 1.1527i). Time 05:56 − 04:44 = 72 min, with pairs 3 and 4 beside it (forecast 35 min).
