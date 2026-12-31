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
