# forecast.md: #1335 growwhy, forecasts in the order written

## F1. Where the growth ends (written 2026-12-29 16:22 UTC, before any run at D 3.55 to 3.7)

Data in hand: solver/newmath/ring_waves_rates.csv. Best Re lambda over l = 2..16: D 3.3 +0.62, 3.4 +0.47 (l = 4; +0.68 at large l),
3.5 +0.139 (l = 4, 6), 3.8 -0.41 (l = 2). The fall from D 3.4 to 3.5 is 0.33 per 0.1 in D (large l: 0.69 to -0.05 at l 24).
Chord from 3.5 to 3.8: -1.8 per unit D, zero at D 3.576. The local slope at 3.5 is steeper (-3.3 per unit), the curve must flatten before 3.8.

Forecast: the largest rate over l = 2..24 crosses zero at D = 3.55 (range 3.53 to 3.58).

| D | largest Re lambda over l = 2..24 | at l |
|---|---|---|
| 3.55 | +0.03 (range -0.04 to +0.08) | 3 to 6 |
| 3.60 | -0.10 (range -0.2 to -0.02) | 2 to 4 |
| 3.65 | -0.22 (range -0.3 to -0.1) | 2 or 3 |
| 3.70 | -0.32 (range -0.4 to -0.2) | 2 |

Wrong if: a rate above +0.05 at D 3.6, or below -0.1 at D 3.55, or the best l above 8 at D 3.6 or more.
The result must not move by more than 0.01 between two harmonic counts of the background (all kept vs the first 6 even harmonics).

## F2. Three explanations (written 2026-12-29 16:26 UTC, before any step-2 test; step-1 scans at 3.55 to 3.7 running, not yet read)

Background: n = D - 2; measured best Re lambda is n/2 minus a drop at D 3.2 to 3.4 (stable ring), +0.139 at D 3.5, negative from about 3.55.
All three tests use the same leading wave (the mode with the largest Re lambda at each D, l = 4).

### (a) Slow light leak, lambda = n/2 - K/2

K = rate of decay of the count of rays still inside, from `light_rays_check.py caught`: K = ln(N_k / N_{k+1}) / (T_half) taken between half echoes 3 and 5 where
the count is above 20, else as a bound, with T_half = pi/om of the state.  Prediction: lambda_pred = n/2 - K/2.

| D | K predicted | lambda_pred | measured best Re lambda |
|---|---|---|---|
| 3.2, 3.3, 3.4 | small, 0 to 0.4 (a ring keeps rays; the count plateaus at 44, 14, 10) | n/2 - 0.1 = 0.5 to 0.6 | +0.62 .. +0.68 |
| 3.5 | large, 1.5 to 3 (counts 44, 1 after 3, 5 half echoes) | 0 to -0.5 | +0.139 |
| 3.8, 4 | larger than at 3.5 | below -0.5 | -0.41 (3.8), -0.65 (4) |

Expectation: (a) fails.  It gets the sign pattern right but the wrong place for the crossing: lambda_pred crosses zero near D 3.45 to 3.5, measured near 3.55.
Refuted if: |lambda_pred - lambda_measured| above 0.15 at D 3.5, 3.8 or 4, or lambda_pred crossing zero more than 0.05 in D away from the measured crossing.
Supported only if both agree within 0.1 at every D from 3.2 to 4.

### (b) Echo pumping

Replace c and a by their echo average (harmonic k = 0 only), then by the first 2, 4 and 6 even harmonics, and rerun rates.
Written probabilities: 55% growth dies when frozen at D 3.5, 45% it stays.
Prediction (the 55% case): with k = 0 only, D 3.2 to 3.4 keep growth (a static ring needs no echo), D 3.5 drops to |Re lambda| below 0.05 for every l, and at 3.6 and above all rates are negative and about as in the full background (within 0.1).
So the D 3.5 growth needs the echo, and the crossing D moves down from about 3.55 to about 3.45 or less when frozen.
Refuted (not needed) if: the frozen background has a rate above +0.07 for some l from 2 to 16 at D 3.5.  Refuted as the only cause if the frozen rate at D 3.4 is also below +0.2 (then the ring itself needs the echo).
A frozen background is an autonomous but not an Einstein solution: a match here says the echo is needed, not that it works by a stated mechanism.

### (c) Energy balance

Positive energy E_t, d(E)/dtau = volume terms - flux through x = 1.  The flux term is minus a square at x = 1, so it is a loss at every D and l by construction.
Predictions:
1. The sum of the terms equals 2 Re lambda to 1e-3 over an echo (true by construction, a check of the code and the algebra, not of the physics).
2. From D 3.4 to 3.8 the flux term changes little (less than 30% of the change in 2 Re lambda); the sign change comes from the volume terms (the (n-1)c and D_r c pieces), which fall as D rises.
3. The volume growth sits in x from 0.7 to 1 (at least 60% of its integral), not near the center.
4. The planted flat-space test sums to the exact rate -l-k.
Refuted if: the flux term carries more than 60% of the change in 2 Re lambda between D 3.4 and 3.8, or the volume terms keep their size and the sign flip is the flux alone.

## F3. Run times (written 2026-12-29 16:43 UTC)

Measured: one rates run at D 3.55, l 4 without checks 30 s; with the three checks 3 to 4 min per (D, l) at D 3.55 to 3.7 (scans at 4 processes).
| job | count | forecast | 
|---|---|---|
| step-1 scans, D 3.55 3.6 3.65 3.7, l 2 3 4 6 8 12 16 24, with checks | 4 processes | done by 17:25 UTC (+-20 min) |
| energy, D 3.4 3.5 3.6 3.8 x l 4 2 8, one process | 12 runs | 2 to 4 min each, 40 min in all |
| frozen, kmax 0 2 4 10, no checks | 4 D x 4 l x 4 kmax = 64 runs | 1 min each, 70 min on one process |

## F4. Leak and frozen run times (written 2026-12-29 17:11 UTC)

Leak: 10 states, 20000 rays each over 5 half echoes, one process; forecast 3 to 10 min per state, 60 min in all. Frozen: 24 jobs with 4 kmax each, no checks, two processes; forecast about 4 min per job, 50 min in all. Both done by 18:20 UTC.

## F5. Instructions at 2026-12-29 17:39 UTC: forecasts for items 1 to 4, written before their runs

Premise check on item 3 (from light_rays_rings.csv, D 3.2, 3.3, 3.4): the distance between the stable and the unstable ring in x is 0.0361, 0.0397, 0.0310, and in (x, y) 0.402, 0.041, 0.085. It is not monotone, so a square-root law for a pair born together cannot be fitted to these three D. The stable ring's trace is -0.228, -1.669, -1.952, and goes toward -2 (a period doubling, not a saddle-node); the unstable ring's trace is 34.9, 18.7, 9.56. So two scenarios are tested at D 3.425, 3.45, 3.475: (S1) the stable ring meets the unstable one (saddle-node, traces both to +2), (S2) the stable ring's trace passes -2 (flip), and a pair of rays closing after 2 half echoes appears (`rings --mult=2`).

| item | forecast | refuted if |
|---|---|---|
| 1 other weights w = x, x^2 on the energy, D 3.4 to 3.8, l 4 | the sum is 2 Re lambda to 1e-3 for every w (true by construction). The feed (vol + dc + da) stays within 0.35 of 1.1 to 1.25 at all four D. Flux plus transport carries more than 70% of the change of 2 Re lambda from D 3.4 to 3.8 | the feed changes by more than half of the change of 2 Re lambda for some w |
| 2 ring of the echo average | the averaged state (a, c replaced by their echo mean) has a stable ring at D 3.5 and loses it between D 3.6 and 3.7. The frozen rate (kmax 0, best l of 2, 4, 8, 12) crosses 0 at D 3.62 (3.58 to 3.70), and within 0.05 of where the ring is lost | no ring at D 3.5, or a ring at D 3.8, or the two D differ by more than 0.1 |
| 3 birth of the real ring | S2 (flip) is more likely than S1 at 60%. The first of D 3.425, 3.45, 3.475 without a closed ray after one half echo is D 3.475 (3.45 to 3.5). The rates at D 3.425 to 3.475 are positive for l 2 to 16 | a ring at D 3.5, or none at D 3.425 |
| 4 window | the flux through x = 1 per unit energy, -flux, equals the ray leak K_2_3 within 30% at D 3.5, 3.6, 3.8 (l 4); at D 3.4 the flux is below K_2_3 by more than 30% (the waves are held by the ring). K_2_3 is chosen after seeing the table, as t5 asked | the ratio flux / K_2_3 is outside 0.7 to 1.3 at D 3.5 or 3.6 |

## F6. 2026-12-29 17:44 UTC: run times of the next queues, written before they start
Energy with weights x^0, x^1, x^2 (12 jobs, 3 at a time, each about as long as the earlier energy runs, 5 to 15 min): all done by 18:59 UTC.
Averaged-ring result (ran 7 s per state, so no forecast of time): rings at rest at D 3.2 to 3.6 and none at 3.65 (see F5, forecast: lost between 3.6 and 3.7).

## F7. 2026-12-29 17:44 UTC: D_birth, written before D 3.425, 3.45, 3.475 are sampled
From the rows of light_rays_rings.csv at D 3.2, 3.3, 3.4 (stable ring x 0.02971, 0.04396, 0.06401; unstable ring x 0.06579, 0.08363, 0.09498):
| fit | D where it ends | note |
|---|---|---|
| distance^2 in x linear in D, last two D (3.3, 3.4) | 3.555 | distance^2 1.58e-3, 0.96e-3 |
| the same, least squares on all three | 4.05 | the three distances (0.0361, 0.0397, 0.0310) are not monotone, so the law does not fit |
| trace of the stable ring linear in D, last two D | 3.417 | traces -1.669, -1.952; -2 is a flip, not a birth |
Forecast: the ring pair is not a clean saddle-node. The stable ring's trace reaches -2 near D 3.42 (3.41 to 3.44). Closed rays after one half echo still exist at D 3.425 and 3.45 (unstable ones with negative trace), and the last D with a closed ray is 3.45 or 3.475 (3.5 has none). D_birth by the sqrt law is not a number the data of 3.2 to 3.4 can give; the fit with the last two D (3.555) is refuted if the rings are gone before 3.5, as the D 3.5 sampling already says.
Refutation: a closed ray at D 3.5 (already refuted by light_rays_rings.csv, so this row is a statement about the sqrt-law fit, not a test); a stable ring (|trace| < 2) at D 3.45 or 3.475.

## F9. 2026-12-29 18:21 UTC: rates at D 3.425, 3.45, 3.475 (nq 400 states), written before the runs
Known (ring_waves_rates.csv, rank 1): D 3.4: l 2 +0.33, l 4 +0.47, l 12 +0.66, l 24 +0.69 (rises with l, ring-like, n/2 = 0.70); D 3.5: l 4 +0.14, l 12 +0.09, l 24 -0.05.
A real stable ring exists at D 3.425 and 3.45 and not at 3.475 (birth between, from F7's result).
Forecast: rates at the larger l stay near the ring value n/2 (0.71 and 0.72) while a ring exists, and fall in the step from D 3.45 to 3.475.
| D | l 24 | l 12 | l 4 | l of the largest rate |
|---|---|---|---|---|
| 3.425 | +0.55 to +0.70 | +0.55 to +0.70 | +0.35 to +0.55 | 12 or more |
| 3.45 | +0.35 to +0.70 | +0.35 to +0.65 | +0.25 to +0.50 | 12 or more |
| 3.475 | -0.15 to +0.40 | 0.0 to +0.40 | +0.1 to +0.35 | 4 to 12 |
Refutation: l 24 at D 3.475 above +0.55 (ring-like rate with no ring), or l 24 at D 3.425 below +0.3 (no ring-like rate with a ring), or the largest rate at 3.425 at l <= 4.
Time: 24 jobs (8 l x 3 D) with the three checks, 3 at a time beside 2 frozen runs; each 3 to 4 min at D 3.55, finer states may be slower: done by 19:05 UTC (+-20 min).

## F10. 2026-12-29 18:46 UTC: the window D 3.425 to 3.55, written before its runs (item 4)
Runs: leak counts at D 3.425, 3.45, 3.475 and energy terms (l = 4, x^0) at D 3.425, 3.45, 3.475, 3.55. K_2_3 is the leak measure, chosen after seeing the table of D 3.2 to 4 (said so in the note).
Forecast from F5 row 4 and the rows at 3.4, 3.5, 3.6: the feed stays 1.1 to 1.25 at all four D. The ratio -flux / K_2_3 is below 0.7 at 3.425 and 3.45 (where a ring holds waves, like 0.38 at 3.4) and within 0.7 to 1.3 at 3.475 and 3.55. 2 Re lambda at l 4 is +0.79 (3.425), +0.63 (3.45), +0.45 (3.475), 0.00 to -0.07 (3.55), from the rates just measured.
Refutation: ratio above 0.7 at 3.425, or below 0.7 at 3.55; or the feed outside 0.9 to 1.4 at any of the four.
Time: 4 energy runs of 8 to 15 min and 3 leak runs of about 3 min, 2 at a time beside the controls: done by 19:25 UTC (+-20 min).

Pause note 18:47 UTC: a note said busy jobs on dh370 are paused 4 to 8 min for another session benchmark; they resume by themselves. Excluded from the F10 run times.
Pause note retracted 18:47 UTC: a note said the pause was called off, nothing was paused; the F10 timings count as usual.

## F10 score (read from ring_waves_cause.py tables, window table)
Ratio -flux / K_2_3 at 3.425, 3.45, 3.475, 3.55: 0.515, 0.662, 0.779, 0.948. Forecast below 0.7 at the first two: met. Within 0.7 to 1.3 at the last two: met. Feed 1.108 to 1.160 at the four D (bar 0.9 to 1.4): met. 2 Re lambda at l 4: +0.7932, +0.6270, +0.4538 inside the forecast values, and -0.0715 at 3.55, 0.0015 outside the forecast range 0.00 to -0.07 (not met by that margin). The ratio rises smoothly with D and passes 1 near D 3.6: no sharp edge at the birth of the ring pair.

## F11. 2026-12-29 18:50 UTC: final control runs, written before they start
10 runs (identity, leak, avgring, tables plain and mutated, flat), 3 at a time. Forecast: every plain run exits 0, every mutated run exits 1, all done by 19:12 UTC (flat takes about 5 min, the others 1 to 3). Refuted if a mutated run exits 0.

## F12. 2026-12-29 19:02 UTC: averaged-V rings and consistent frozen pairs, written before the runs
V = alpha^2/x^2 - a^2 extrema (planted: constant c 1.3, a = 1 + 6 x^2, roots 0.4779 and 0.7855 from the polynomial 2 b s^2 - b c^2 s + c^2 = 0, s = x^2). Forecast: the table repeats the earlier reading of five averages (A means of a and c: extremum at D 3.5 near x 0.074, none at 3.55; B means of a and alpha: none at 3.5; C means of a^2 and alpha^2: none at 3.4; D means of ln: extrema up to 3.6; E ray energy: extremum at 3.475 near 0.0745, none at 3.5). Refuted if A has an extremum at 3.55 or D has none at 3.5.
Frozen runs, l 2 and 4 at D 3.4, 3.5, 3.55, 3.6: (i) c = exp(mean ln c), a^2 = mean a^2 (satisfies x c_x = (n-1) c (a^2-1) to 1e-9), (ii) means of c and a with the W_x/x coefficient n + x c_x / c. Forecast: neither is above the real rate at D 3.55 and 3.6 for both l, so "the averaged background grows faster than the real one" is withdrawn at those two D; at D 3.4 both stay positive. Refuted if both variants exceed the real rate at 3.55 and 3.6 for both l.
Time: 16 runs of 2 to 4 min, 4 at a time: done by 19:45 UTC (+-15 min).

## F12 score (read from ring_waves_cause.py tables, 2026-12-29 19:10 UTC)
V table: A has an extremum at D 3.5 (x 0.0740) and none at 3.55; B none at 3.5; C none at 3.4; E 0.0744 at 3.475 and none at 3.5; D has extrema at 3.5. Met, and it reproduces the readings forecast. D and F have extrema up to D 3.65, not 3.6 as expected: not met by one step. Planted check (bar 1e-9, all six averages) passes; `--mutate=novterm` exits 1.
Frozen pairs, l 2 and 4: both (i) and (ii) are above the real rate at every D and l, including 3.55 and 3.6 (differences +0.05 to +0.14 for (ii), +0.22 to +0.72 for (i)). Refuted: "the averaged background grows faster than the real one" is not withdrawn. The size of the margin depends strongly on the pair. Run times 44 to 184 s, all done by 19:05 UTC, inside the forecast.

## F13. 2026-12-29 19:24 UTC: D 3.6, l 16 (row -0.926289, starred; another program has -1.080), written before the runs
Runs: `ring_waves.py rates` on lowDhm_D3.6000_M96_nq240 at l 16, --nochecks, dxi 0.0125, 0.01 and 0.0075 (default 0.02 gave -0.926, its grid check -0.964), 3 at a time.
Forecast: Re lambda moves toward -1.08 as dxi falls and the three finer values agree within 0.02 with each other: the dxi 0.0075 value is in -1.00 to -1.12 (65%). If it does not settle the row is dropped.
Time: 15 to 60 min each (cost goes as dxi^-2 or worse), done by 20:35 UTC (+-30 min).
Added 19:35 UTC: dxi 0.0125 -> -1.0212, 0.01 -> -1.0641 (rank 1 logs); dxi 0.006 and 0.005 started to see whether it settles.

## F13 score (2026-12-29 20:10 UTC, read from scan/l16_dxi*.log)
Rank 1 at dxi 0.02, 0.0125, 0.01, 0.0075, 0.006, 0.005: -0.926, -1.021, -1.064, -1.072, -1.036, -1.042. The dxi 0.0075 value is in -1.00 to -1.12: met. The three finer values agree within 0.02: refuted (0.01, 0.0075, 0.006 spread 0.036; the four finest 0.036). Re lambda does move toward -1.08 as dxi falls from 0.02 to 0.0075, then moves back. Time: done 20:11 UTC, inside the window. Outcome by the rule written: the row is dropped.
