
## mode_reaction.py chain, 29 Dec 09:47 UTC (written after the J 60 M 13 test, before the J 60 M 23 runs)
Forecast: with the reaction on (scale 1) the three rates of solutions 2, 3, 4 at the lowest D of chain_finite_pairs.csv agree with the solved ones to 1e-3 (J 60, M 23; the M 13 run of solution 2 was 2.2e-4 off in the steady rate, 5e-5 and 3e-5 in the pair).
With the reaction off (scale 0) the steady rate is 2 to 2e-4 and the pair is the test field's complex pair near 2.34 + 0.909i (solution 2).
Time: 5 to 15 min per state.

## mode_reaction.py slope, 29 Dec 10:01 UTC
Runs: solution 2 at D 371.121 and 1468.42 (J 60, M 17), scales 1 and 0, steady rate. Forecast: (rate1 - rate0)/e = a1 = -0.472663 within 0.02 at D 371 (O(e) correction of size a2 e, with |a2| about 100 from D 18 and 35 would give -0.27 at e = 0.0027: so expect -0.47 + about -0.1 to -0.3, i.e. a value between -0.9 and -0.6 at D 371, closer to -0.47 at D 1468). Mutation sign must move it by order 1.
Score D 371.121 (10:04 UTC): shift/e -0.781181, inside the forecast band (-0.9, -0.6). Reading it as a1 + a2 e gives a2 = -114. Forecast for D 1468.42: -0.55 +- 0.03; D 167.939: -1.16 +- 0.15 (e = 0.00606), if the e-linear reading holds.

## mode_reaction.py --harm=H and --off=..., written 29 Dec 10:22 UTC, before any run
Averaged background: every background series (Y, Z, E, c, uE, W, B, G, then 1/c and Y^2 from them) kept only at harmonics |h| <= H. Solution 2, D 16.27, 18.058, 20.47, 23.80; J 60, M 13; scale 1 (reaction) and scale 0 (test field); pair = the two lowest complex or real rates above the steady one, sq = (Im)^2 for a complex pair and -(half difference)^2 for a real pair.
Forecast:
1. H = 0 (means only; Y, Z, W are odd, so zero): the families do not couple. Scale 0 sq at D 18.058 about 0.79 (the tones table: sq_avg 0.786). Scale 1 moves the mean by -0.1 +- 0.1 and keeps sq above 0.3: no merge at H = 0.
2. The pair meets (sq = 0) only for H >= 2, and the solved D of the merge (19.23) is reached within 1.5 only at H = 4 or more. H = 1 does not meet.
3. Terms switched off at scale 1, full background (reproduces the ablate table at its steady and pair, within 0.01 at M 17): lop moves the most, the pair stays complex with lop off (as the table says); ze and pz move by under 0.1.
Scoring: the rows will be set against this list in the same file.
Score D 1468.42 (10:10 UTC): shift/e -0.551618, inside -0.55 +- 0.03. The line through D 371 and D 1468 meets e = 0 at -0.4743, 1.6e-3 from a1 (-0.472663): the first-order claim holds to the e^2 term, which this reading does not separate.
Score D 167.939 (10:27 UTC): shift/e -1.145114, inside -1.16 +- 0.15. Quadratic fit in e through the three D (167.9, 371.1, 1468.4) gives a1 = -0.473176, 5.1e-4 from FRONT_SLOPE's -0.472663 (the two-point line: -0.474396). The fit's error is the e^3 term; it is a fit-choice spread, not an enclosure.

Scale-1 check (11:31 UTC): steady rate of s2 D 18.058 at J 60 M 13 passes (exit 0); --mutate=gauge also exits 0 (a0 only reparametrizes the map, so it is not a control); noeps exits 1. The one-step 0 -> 1 continuation of the pair lands on a wrong root (-0.107 + 2.70i): steps of 0.25 now.

Score of harm runs at D 20.4744, scale 1 (12:22 UTC; sq of the first pair, full stack 0.0238): H=1 0.785, H=2 0.155, H=3 0.188; H=0 lost the root at scale 1 (jumped to -1.05+2.74i, row discarded). Forecast "merge only for H >= 2": no, at H = 2, 3 the pair is still apart by 0.15-0.19; H = 4, 6, 8, 12 queued.
Solution 4 at J 110 M 17 steady 1.46522 against solved 1.38950 (0.076): M 17 is too few harmonics for solution 4 (its state has M 41); M 13 and M 21 run for the trend.
12:36 UTC: D 20.4744 scale 1 sq of the first pair: H=4 lost the root (scale 0.75 gave 0.194), H=6 0.0366, full 0.0238. So the pair nears the full result only from H about 6 up. Queued: D 23.8003 and 28.5071 for the full stack and H=6, to extrapolate the zero of sq in D (quadratic through the three D; the spread of the fit is a fit-choice spread).
12:50 UTC: scored. Full stack at scale 1 gives for the first pair at D 20.4744 2.364653 + 0.154227i (solved 2.364671 + 0.154281i) and at D 23.8003 2.333980 + 0.295861i (solved 2.334007 + 0.295888i); H = 12 equals the full run to 1e-5 in sq, H = 8 is 0.0223, H = 6 0.0366 (full 0.0238).
Forecast for the term switches (written before the runs): at D 20.4744 with one term off, sq at scale 1 (full 0.024): lop off makes sq about 0.5-0.8 (t5's table: the pair stays apart), dw off moves it the other way (real pair, sq below 0), f1, pz and ze move it by less than 0.1 (single switches), as in t5's rates at D 18.058.
13:17 UTC: scored the switches at D 20.4744 scale 1 (full sq 0.0238): lop off 0.472 (forecast about 0.5-0.8: at the low edge, in D 23.8003 0.536), pz off 0.0309, f1 off 0.0286 (both below 0.1, as forecast); ze: pending; dw off lost its root at scale 1 (jump to 0.10 + 2.75i, row discarded), rerun in steps of 0.1. The --mutate=avgc control did nothing at --harms=-1 (sq 0.023786, the full value) because it acts inside the harmonic cut; it is rerun at --harms=2 (unmutated 0.154591).
13:37 UTC: ze off at D 20.4744: sq 0.0304 (forecast: below 0.1, ok). dw off loses the pair already at scale 0.1 (jump to 1.00 + 2.73i), so no path from the test pair at scale 0 reaches a pair; that is also what t5's table says at D 18.058 (dw off: 1.325, 1.863, 3.134, 3.465, 1.061 + 1.925i, no pair near 2.3). Forecast for the rates run at D 18.058 with dw off, J 60 M 13: the four listed rates to within 3e-3 of t5's.
13:51 UTC: dw off rates at D 18.058, J 60 M 13, against t5's table (J 100 M 29): 1.859609 (1.86260), 3.133472 (3.13351), 3.465427 (3.46549), 1.067469+1.928384i (1.06129+1.92519i): differences 3.0e-3, 4e-5, 6e-5, 7e-3. Forecast within 3e-3: two of four miss (the truncation J 60 M 13).
