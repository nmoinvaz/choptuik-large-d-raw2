# I1335-sph3-dh170: forecast, written 2026-12-31 14:10 UTC before the first run on solution 3

Inputs: NONSPHERICAL_SECOND.md (solution 2 at D 4.13125: two growing scalar-type modes at each l = 2, 3, 4; the l = 4 pair ends
before D 4.53, l = 3 before 4.73, the second l = 2 mode before 4.93, the first l = 2 mode is still +0.125 at D 5.93), WAVES_HIGHER.md
(solution 3's test waves end above solution 2's: l = 16 at 4.156 against 3.895; l = 4 and 8 still grow at 4.22 and 4.34),
the round modes (solution k has 2k - 1).

## Stage 1: scalar type of solution 3 at D 4.1, l = 2, 3, 4

Rule: the number of growing nonspherical scalar-type modes at each l is 2 (k - 1) for solution k, which gives 0, 2, 4 for
solutions 1, 2, 3 (two more than solution 2, as the round modes gain two per solution). The ends of solution 3's modes lie
above solution 2's by about the shift of the test-wave ends (+0.3 to +0.5 in D at l = 16 to 4).

| l | D 4.1: growing, kept by the filter | leading mode stops growing at D |
|---|---|---|
| 2 | 4 | above 7 (solution 2: near 7 by a line through three rates) |
| 3 | 4 | 6.0 to 6.5 (solution 2: 4.53 to 4.73) |
| 4 | 3 or 4 | 5.5 to 6 (solution 2: 4.13 to 4.53) |

Dropped, unphysical modes (M_t 0.6 to 0.9, the family +1.35, +1.24, +1.13 on solution 2) are expected again, at about +1.3 to +1.6.
Confidence: about 40%. The count may come out as 3 at l = 4 or 5 at l = 2.

## Stage 2 costs

A sampled background of solution 3 passes `sw bg` at 1e-5 with Nq = 2400 and Nt = 1024 (WAVES_HIGHER.md needed that for waves).
Forecast: Nq 800 fails, Nq 1600 or 2400 passes at D 4.1 (50%). One scalar run at x_min 0.0016 takes 25 to 60 min on one thread.

## Stage 2 update, 2026-12-31 14:35 UTC
Result so far: D 4.1 background passes `sw bg` only at Nq 2400 with Nt 768 (tt 3.7e-08, rr 1.4e-08). Nq 3200 at Nt 384 gives the same 7.9e-5 as Nq 2400 at Nt 384, so the time grid limits it.
Forecast: the samples at D 4.16, 4.55, 5 and 6 (Nq 2400, Nt 768) take about 25 min each on one thread and pass at 1e-5 (70%). The scalar runs at D 4.1, l = 2, 3, 4, x_min 0.0016, take 1 to 3 h each on one thread, under 1 GB each.

## Stage 2, tail finding, 2026-12-31 14:47 UTC
At D 4.1 the scalar run at x_min 0.0016 on the Nq 2400, nt 768 background reports a coefficient tail of 2.1e-2 (solution 2 at D 4.13: 6e-7). Stopped the three runs after 4 min. The tail by x_min on this background is 4.1e-4 (0.01), 5.6e-2 (0.004), 9.1e-2 (0.0016); the background equations fail below x = 0.012 (rr 8e-2 at x = 0.004), and halving the time step cut the residual at x = 0.012 from 5.8e-2 to 2.6e-4.
Forecast: nt 1536 or 2048 brings the tail at x_min 0.004 under 1e-5 (60%). Samples at nt 1024, 1536, 2048 take 30 to 90 min on one thread.

## Stage 2 scalar runs at D 4.55, 5, 6, 2026-12-31 15:35 UTC
Backgrounds at Nq 2400, nt 768 pass `sw bg` at D 4.16 (rr 4.9e-09), 4.55 (4.4e-07), 5 (2.0e-08), 6 (1.3e-09). Coefficient tail at x_min 0.0016: D 4.16 1.2e-02 (too high), D 4.55 1.2e-04, D 5 1.3e-07, D 6 8.7e-10.
Forecast: scalar runs at x_min 0.0016 take 1 to 2 h each (about 30,000 steps per half echo, 150 s per iteration, 8 to 12 iterations). D 4.55: l = 2 has one or two growing modes, l = 3 one or none, l = 4 none that pass the filter. D 5 and 6: l = 2 has one growing mode at most, l = 3 and 4 none. Four jobs at once, 4 GB at most.

## Stage 2 scalar runs at D 4.1, 2026-12-31 16:54 UTC
Scored: D 4.55 l = 2, 3, 4 took 72 min each (forecast 1 to 2 h, hit). Growing modes passing the filter: l = 2 none (two at +0.67, +0.42 sit just over M_t 1e-3), l = 3 two (+0.486, +0.315), l = 4 one (+0.326; +0.194 at M_t 4.4e-3). Forecast was one or two, one or none, none: l = 3 and l = 4 missed.
Tail at D 4.1 by nt (x_min 0.0016): 768 9.1e-2, 1024 3.7e-3, 1536 1.1e-4. Runs at D 4.1 use nt 1536 (tail like D 4.55's 1.2e-4); nt 2048 follows as the check.
Forecast: D 4.1 l = 2, 3, 4 at nt 1536 take 2 to 3 h each (1537 harmonics, twice D 4.55's work per iteration). Growing modes passing the filter: l = 2 two to four, l = 3 two to four, l = 4 one to three.

## Stage 2 scored and next, 2026-12-31 18:52 UTC
Scored: D 4.1 at x_min 0.0016 (nt 1536) converged in 8 iterations, 70 min (l = 2, 3) and 41 min (l = 4), forecast 2 to 3 h (over). Every candidate has M_t 0.14 to 0.86 and fails the filter: no growing mode passes at D 4.1 yet. Forecast of two to four (l = 2, 3) and one to three (l = 4) is open until the lower x_min runs end.
D 5: l = 2 two modes pass (+0.567, +0.403), l = 3 and l = 4 none pass (+0.290, M_t 1.5e-3; +0.031, M_t 1.2e-2). D 6 l = 2: none pass (+0.447, M_t 3.8e-3; +0.413, 2.2e-3).
nt 2048 tail at x_min 0.0016: 9.6e-6; `sw bg` passes (rr 1.8e-8).
Next: M_t of a physical mode in solution 2 fell by about 100 per step of 2.5 in x_min. Forecast: at x_min 0.0005 on nt 2048, the D 4.1 candidates reach M_t below 1e-3 for l = 4 (0.14 now) and l = 2, 3 (0.5 to 0.9) fall by 2 to 3 orders, so l = 2, 3 pass or sit at a few 1e-3 (50%). Cost per run 4 to 6 h. D 4.55 l = 2, 4 at x_min 0.0008: the marginal modes (+0.666, +0.420; +0.194) drop under 1e-3 (70%), 2 to 3 h.

# I1335-sph3-dh610: continuation on this machine, forecasts written 2026-12-31 19:35 UTC before the first run here

The text above is dh170's, kept as it was. Its D 4.1 forecast of 4, 4 and 3 or 4 kept modes at l = 2, 3, 4 stays open.

## Trust check

Samples at Nq 2400, nt 768 of D 5, 4.55, 6 and at nt 2048 of D 4.1 start now (four processes, 20 to 90 min each). Then D 5, l = 2 again at x_min 0.0016 (stored: 85 min, rates +0.566755+0.0832i and +0.403083+0.3765i, kept).
Forecast: both stored rates return to 1e-6 (85%), the three dropped rows too. Time 85 to 120 min, since this machine runs at load 10 to 12.

## Stage 2 continuation

D 4.1, nt 2048, x_min 0.0005, l = 2, 3, 4: about 5 h each (3.2 times the steps of x_min 0.0016, 1.33 times the harmonics). Forecast: l = 4 has one or two modes under M_t 1e-3 (65%), l = 2 and l = 3 have at least one mode under 1e-2 and none under 1e-3 (50%).
D 4.55, x_min 0.0008, l = 2, 4: 2.5 h. The +0.666, +0.420 modes at l = 2 drop to M_t under 1e-3 (65%); the l = 4 mode +0.194 too (65%).
D 6, l = 3, 4: 1.5 h each, no mode passes (80%).
Peak memory at most 2 GB per process, 7 processes at most.

## D 4.55 at x_min 0.0008 scored, 2026-12-31 20:47 UTC
Scored: l = 2 and l = 4 each took about 81 min (4892 s and 4774 s; forecast 2.5 h, over) in 8 iterations, exit 0. Kept at the bar (M_t at most 1e-3, E_tr and G_tt at most 1e-2): l = 4 +0.32593+0.3834i (M_t 5.4e-4). l = 2: +0.66626+0.5222i M_t 1.7e-3 (over), +0.42010+0.2089i M_t 1.0e-3 (on the bar, printed 1.0e-03). l = 4 +0.19351+0.4265i M_t 4.5e-3 (over). Forecast (65% that all three drop under 1e-3) missed: M_t of these did not fall with x_min. Values from sc_D4.55x0008_l2.log and _l4.log.

## Controls scored, 2026-12-31 21:55 UTC
Solution 1, D 3.5, l = 2 (scalar_waves.py rates, then `score` against scalar_waves_rates.csv). good: rates return, miss 0.0, exit 0. shift (a, c scaled by 1.01): both stored rates missed, exit 1. coupling (`--mutate=coupling`): both missed, exit 1. wrongl (`--wrongl=1`): both missed, exit 1. All three mutations fail, as required.

## Stage 4 forecast, 2026-12-31 21:56 UTC, written before the runs
Solution 2, D 4.13125, x_min 0.0016, --B=28 (default 14), l = 2 and l = 4, no checks. Stored (B = 14): l = 2 keeps +0.55222+0.2914i and +0.19720+0.8278i; l = 4 keeps +0.22934+0.8388i and +0.05522+0.1432i. Time: B = 14 took 26 min at l = 2 on an idle machine; the machine now is at load 15 and B = 28 doubles the block work, so 1.5 to 3 h each.
Forecast: the stored kept modes come back to 1e-4 (85%). A further growing mode passing the filter appears at l = 2 or l = 4 with probability 25%.
What it can show: whether the search at block 14 missed a growing mode of the same map that a block of 28 reaches. It cannot show the absence of modes the filter rejects, nor modes the time-domain map at this x_min and grid cannot hold.

## Stage 4, solution 2 scored, and solution 3 forecast, 2026-12-31 22:56 UTC
Scored: solution 2, D 4.13125, x_min 0.0016, B = 28: l = 2 took 3027 s and l = 4 3198 s (exit 0, 8 iterations; forecast 1.5 to 3 h, over). The kept modes are the stored ones: l = 2 +0.55222+0.2914i (M_t 1.2e-4) and +0.19720+0.8278i (6.3e-5); l = 4 +0.22934+0.8388i (1.4e-4) and +0.05522+0.1432i (6.9e-5). No other mode passes the filter; the next candidates fail it (l = 2 +0.18887, M_t 0.80; l = 4 +0.06443, M_t 0.88). Forecast hit (stored modes back, no new one; the 25% case did not occur). Values from sc_S2D4.13B28_l2.log and _l4.log.
Solution 3, D 4.1, nt 2048, x_min 0.0005, B = 28, l = 2 and l = 4 (started now; B = 14 took 12328 s at l = 2 and 12135 s at l = 4 under load 15, so about 6 to 7 h each). B = 14 results for comparison: l = 4 two modes pass, +0.63393+0.0298i (M_t 7.3e-4) and +0.52136+0.5274i (7.8e-4); l = 2 none under 1e-3 (+0.75684 M_t 5.1e-3, +0.50391 6.2e-3).
Forecast: l = 4 returns the same two and no third that passes (70%). l = 2 returns +0.75684 and +0.50391 at the same M_t, and a further mode that passes appears with probability 20%.

## Stage 5 forecast, 2026-12-31 22:59 UTC, written before the changes (budget 2 h, to 00:58)
Row: solution 2 D 5.93125, test field l = 2, bg5 background, defaults (x_min 0.01, dxi 0.02, diss 5, no xs). Baseline run (25 s, r5/v/tes_base_l2.log): rate +0.10563+1.0189i, grid check +0.14757 (spacing 0.015), dt check unchanged, x_min check +0.10586; |W| peak at x = 1.0. Not converged (d(grid) 4.2e-2).
One change at a time, each 20 to 60 s: (1) --diss=20, (2) --diss=100, (3) --xs=0.3, (4) --dxi=0.01 with --diss=5, (5) --order=4.
Forecast: the rate depends on the outer edge x = 1, where the second characteristic has speed 0 and the stencils are one-sided. Damping fixes it if it is a growing grid-scale mode: with probability 55% --diss=100 gives ok 1 (a rate within 1e-2 under the grid check). --xs=0.3 gives ok 1 with 25%. If damping converges the row, the converged rate is below +0.05 (60%): the +0.10 is a boundary artifact.

## Stage 5 results so far and next forecast, 2026-12-31 23:17 UTC (clock read 23:16 before and 23:18 after)
Scored the first forecast (test, D 5.93125, l = 2, baseline +0.10563): --diss=20 gave +0.2348, --diss=100 +0.2357 (neither converged; forecast 55% for ok 1 at diss 100, missed); --xs=0.3 converged (ok 1) at +1.2346, not below +0.05 (forecast 25% for ok 1: it converged, but at a rate that grows with the sponge strength, +0.994, +1.235, +1.337 at sig0 10, 50, 200, and at D 4.13125 the same sponge moves the converged +0.27089 to +0.63242, so the sponge adds growth and is not a neutral check); --dxi=0.01 gave +0.20315 (grid check +0.2335); --order=4 gave -0.09873. No change gave ok 1 with a small rate.
Spacing alone (diss 5, order 6, --nochecks past 0.01): dxi 0.02, 0.015, 0.01, 0.0075, 0.005 give +0.1056, +0.1476, +0.2032, +0.2335, +0.2616; the residual rises from 1e-8 to 1.4e-5. The leading eigenvector is smooth (second difference 1e-3 of its maximum) and its share of sum |W|^2 x^n beyond x = 0.83 to 0.91 is 0.47 at dxi 0.02 and 0.475 at 0.01: its shape does not follow the node count.
Next: the same ladder at order 4 and 8. Forecast: if the rate is a genuine mode that converges slowly, the order 4 and order 8 ladders approach the order 6 ladder from below and above and sit within 0.05 of it at dxi 0.005 (50%); if it is a closure artifact at x = 1 they stay apart by more than 0.1 (35%).

## D 4.1 x_min 0.0005 scored, and l = 2 at x_min 0.00025 forecast, 2026-12-31 23:19 UTC, written before the run
Scored (B = 14, nt 2048, x_min 0.0005): l = 4 two modes pass (+0.63393, M_t 7.3e-4; +0.52136, 7.8e-4), forecast one or two, hit. l = 2 none pass, +0.75684 at M_t 5.1e-3 and +0.50391 at 6.2e-3, forecast at least one under 1e-2 and none under 1e-3, hit. l = 3 two modes pass (+0.68591, M_t 2.5e-4; +0.53080, 3.0e-4), forecast the same as l = 2, missed. The pair of forecasts for l = 2 and l = 3 together missed. Runs took 3.4 h (l = 2, load 10 to 15), forecast 5 h, under.
D 6 l = 4 (x_min 0.0016): no mode grows past M_t 0.5; the leading is -0.059, forecast none passes, hit. D 6 l = 3 is open: the pair +0.30681 sits at residual 2e-8 and the third pair keeps moving at iteration 45.
Next: D 4.1 l = 2 at x_min 0.00025, B = 14, nt 2048, about 7 h on one thread (ends about 06:30 UTC). M_t of +0.757 and +0.504 fell from 0.5 to 0.9 at x_min 0.0016 to 5e-3 at 0.0005, so about 2 orders per factor 3.2. Forecast: both fall under 1e-3 (60%), one of the two (20%), neither (20%). A coefficient tail above 1e-4 at this x_min would void the run (15%).

## Stage 5 order ladder scored, 2026-12-31 23:22 UTC
Test field l = 2 at D 5.93125, leading rate by stencil order and spacing (checks off): order 4: -0.0579 (dxi 0.01), -0.0492 (0.005); order 6: +0.2032, +0.2616; order 8: +0.3608 (0.01), +0.3721 (0.005), +0.3269 (0.02). Forecast: the three ladders sit within 0.05 of each other at dxi 0.005 (50%) or stay apart by more than 0.1 (35%). They stay apart (0.42 between order 4 and 8): second branch, hit. Each ladder alone settles with the spacing, so the limit depends on the stencil at the edge.
Next: the same three orders at D 4.13125, test l = 2 (stored +0.270985, converged row). Forecast: the three orders agree within 0.01 at dxi 0.02 (85%), since the mode is interior (x peak 1.0 is not claimed there).

## Stage 5 order by D scored, and an edge-closure test, 2026-12-31 23:27 UTC (clock read 23:26 before)
Order 4, 6, 8 at D 4.13 (test l = 2): +0.27081, +0.27089, +0.27077, within 1.2e-4 (forecast within 0.01, hit). Leading test and vector l = 2 rows at D 4.53 differ by at most 3e-3 between the orders and the spread grows with D: test 0.032 (D 4.73), 0.17 (4.93), 0.28 (5.03), 0.35 (5.43), 0.42 (5.73); at D 5.93 the first four ranks of the test field all peak at x = 1 and their rates change with the order (rank 1: -0.099, +0.106, +0.327). The table is r5/order_by_D.txt.
Next, one change: a scratch patch (not tracked) of `Grid.stencils` that replaces the one-sided stencil of 2m + 1 points at the last m nodes by the centered stencil of the widest half-width that fits, and a one-sided 3-point (D1) or 4-point (D2) at x = 1. Forecast: with it the leading rate at D 5.93 agrees across orders 4, 6 and 8 within 0.03 (45%), moves by more than 0.1 between orders (35%), and the leading row passes the three checks (30%).

## Stage 5 edge-closure test scored, 2026-12-31 23:28 UTC (clock read after writing)
The scratch closure (centered stencils of the widest half-width that fits at the last m nodes, 3-point D1 and 4-point D2 at x = 1; r5/edge_patch.py) is unstable: the leading rate is +81.5, +82.5 and +82.5 at orders 4, 6 and 8, with a real eigenvalue and the peak at x = 0.98. All three forecast branches missed (none applies to a blow-up). The closure has no stencil of the original kind to hold it: it keeps the interior dissipation but not the wide one-sided rows. I try no variant of it.
Stage 5 stops here (about 37 min of the 2 h used). What stands, as numerical evidence: (1) at D 5.93125 every one of the first four ranks of the test field peaks at x = 1 and their rates move with the stencil order by 0.4 and with the spacing by 0.15; (2) at D 4.13125 and 4.53125 the same code gives the same rate for orders 4, 6 and 8 to 1e-4 and 3e-3; (3) the order spread grows with D from 3e-3 (D 4.53) to 0.42 (D 5.73); (4) damping (diss 20, 100) moves the rate by 0.13 and does not make a row converge; (5) the sponge makes rows converge but adds +0.36 at D 4.13125 where the stored rate is right (+0.27 to +0.63), so it is not a check. Reading: the rows are modes of the outer edge, where the second characteristic has speed 0, and their rate is set by the closure there. Not shown: which closure is right, and what the interior modes at D >= 4.9 are, since the edge rows lead.

## Stage 3 end check at D 4.22, forecast written before the runs, 2026-12-31 23:30 UTC
Background D 4.22 (nt 1024, Nq 2400) passes `sw bg` (tt 1.3e-09, rr 2.5e-09, W 7.9e-09). Reference (WAVES_HIGHER.md, solution 3, test field): l = 4 at D 4.22 +0.4505+0.3672i; l = 8 at D 4.22 +0.2364; l = 16 ends at D 4.157 (rate zero there, positive below); l = 32 ends at 4.045; l = 8 ends beyond 4.34.
Runs: test field at D 4.22, x_min 0.0025, diss 100: l = 4, 8, 16, and at D 4.1 l = 32. Forecast: l = 4 within 0.02 of +0.4505 and its imaginary part within 0.02 (60%); l = 8 within 0.02 of +0.2364 (60%); l = 16 at D 4.22 is below zero or does not converge (65%), and l = 32 at D 4.1 is below zero or does not converge (65%). Each run takes under 10 min. A run that does not converge counts as no check.

## Stage 3 end check, first results, 2027-01-01 00:05 UTC
Test field at D 4.22 (x_min 0.0025, diss 100, default steps), against the forecast of 23:30: l = 4 +0.46459+0.3412i (reference +0.4505+0.3672i; forecast within 0.02 in both parts: the real part is 0.014 off and the imaginary part 0.026 off, miss on the imaginary part), dt check -1.3e-2, not converged. l = 8 +0.24763 (reference +0.2364, off 0.011), dt check -1.13e-2, not converged; the rate at half the step, +0.2363, is the reference to 1e-4. l = 16 -0.2026 (forecast not growing: hit), dt check -1.3e-2; with --nmap=400 -0.1385, dt check -6.4e-2. So the steps per half echo set the rate to 1e-2 here. Next: --nmap=800 for l = 8 and 1600 for l = 16 (one change each), then l = 4 at 800. Forecast: l = 8 at nmap 800 is within 0.003 of +0.2364 and converged (70%); l = 16 stays negative (75%).

## Stage 3 end check scored, 2027-01-01 00:42 UTC
D 4.22, test field, x_min 0.0025, diss 100, one step count per l: l = 4 (nmap 400) +0.45134+0.3659i, ok 1, reference +0.4505+0.3672i, off 8e-4 and 1.3e-3. l = 8 (nmap 800) +0.23635, ok 1, reference +0.2364, off 5e-5: the forecast hit (60%). l = 16 (nmap 1600) -0.21553+0.3332i, ok 1: not growing above its end at 4.157, forecast hit (65%). With defaults l = 4 and l = 8 did not converge and were 0.014 and 0.011 off, so the forecast of 23:30 (within 0.02 of +0.4505 in both parts) missed for l = 4 at default steps and held after the step count was raised. Linear interpolation of l = 16 between D 4.1 (+0.18057, ok 1) and D 4.22 (-0.21553) crosses zero at D 4.155, against the stored end 4.157 (a line through two points, a plausibility check and no result). l = 32 at D 4.1 is running (forecast: below zero or not converged, 65%).

## Stage 3 l = 32 scored, 2027-01-01 03:15 UTC
D 4.1, test field, l = 32, x_min 0.0025, diss 100, default steps: leading rate -0.33994+0.3948i, ok 1 (changes 8.4e-3 grid, 3.0e-3 dt, -5.1e-5 x_min). Forecast (below zero or not converged, 65%): hit. The stored end of l = 32 is 4.045, so D 4.1 lies above it and a decaying rate is the reference's reading; this checks one side of the end only. No background exists at D 4.045 or 4.157, so the ends of l = 16 and l = 32 themselves are not reached.

## Controls scored, 2027-01-01 03:34 UTC
Solution 3 controls (raw r3/ctl): sampler on f96_4.55.rts at nt 768, Nq 2400: unmutated sw bg PASS (exit 0), --mutate=p FAIL (exit 1), --mutate=norm FAIL (exit 1, third run, see its log). sw plant on D 5, l = 2, x_min 0.0016: mode +0.56676+0.0832i kept (M_t 3.3e-05), the same with 0.01 added to K dropped (M_t 3.4e-03), PASS exit 0; --eps=0 FAIL exit 1. The first plant run on D 4.55 at the default x_min kept no mode in either form (exit 1 both) and is void as a check.

## Stage 4, solution 3, D 4.1, B 28, l = 4 scored, 2027-01-01 03:52 UTC
l = 4 (x_min 0.0005, nt 2048, block 28, 17815 s, exit 0): the same two modes come back, +0.63393+0.0298i (M_t 7.3e-04) and +0.52136+0.5274i (M_t 7.8e-04), with the same M_t as at block 14 to the digits quoted, and no further mode passes: the other rows have M_t 0.77 to 0.99. Forecast (same two, no third that passes, 70%): hit. Block 14 left three rows below the top five unconverged (residual 3e-3 to 2e-2); block 28 has them at 4e-6 to 4e-4, and they still break the constraints (M_t 0.9). l = 2 at block 28 is still running.

## Stage 4, solution 3, D 4.1, B 28, l = 2 scored, 2027-01-01 03:54 UTC
l = 2 (x_min 0.0005, nt 2048, block 28, 17939 s, exit 0): +0.75684+0.4813i (M_t 5.1e-03) and +0.50391+0.2514i (M_t 6.2e-03) come back at the same M_t as at block 14; no other row with Re > 0 is kept or marginal (the others: +1.70731 and +0.74350 at M_t 0.65 and 0.83, as before; the new rows are at Re < 0). Forecast (same two at the same M_t, 100% of the forecast's first part; a further mode that passes, 20%): first part hit, the 20% event did not happen.

## D 4.1 l = 2 at x_min 0.00025 stopped, 2027-01-01 08:15 UTC
Not scored. The run reached iteration 8 (27886 s; +0.75684+0.481i and +0.74350+0.010i at residual 2e-10, rates as at x_min 0.0005) and was stopped by me before it ended, so M_t was never written. The forecast (both under 1e-3 60%, one 20%, neither 20%) is neither hit nor missed. Forecast time 7 h (ending 06:30 UTC) was too low: the run took more than 9 h and had not reached iteration 9.
