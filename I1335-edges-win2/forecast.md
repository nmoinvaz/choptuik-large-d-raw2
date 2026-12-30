# Forecasts (written before the runs they forecast)

## Step 1, l = 2 (written 2026-12-30 08:50 UTC)

- Basis: scalar_waves_cross.csv gives 3.973; a line through the stored 3.95 and 4 rates gives 3.9733, and the
  curvature seen from 3.9, 3.95, 4 moves it down by about 0.0005.
- D_2 = 3.9728 (+-0.0003, a guess, not an error bar).
- The two rules differ by less than 3e-5, M 48 and 64 by less than 1e-5, J 16 and 20 by less than 1e-4, J 20 and 24 by
  less than 1e-5.
- Time: not yet known; one solve is timed first.

## Blind forecast for l = 5 and l = 10 (written 09:38 UTC, 30 Dec, before any solve at l = 5 or 10)

From the list D_2 3.973, D_3 3.673, D_4 3.604, D_6 3.555, D_8 3.535 and the light ring's end 3.4627:
1 / (D_l - 3.4627) is 1.96, 4.75, 7.08, 10.8, 13.8, with steps per unit of l of 2.8, 2.3, 1.9, 1.5.
Continuing the steps by eye:

| l | D_l forecast | +- (a guess) |
|---|---|---|
| 5 | 3.573 | 0.002 |
| 10 | 3.524 | 0.004 |

## Runs of the second program (written 13:24 UTC, 30 Dec, before they start)

Basis: one solve takes 28 s (l 2, J 16), 103 s (l 6, J 24), 186 s (l 8, J 32) and peaks at 0.4, 0.8 and 1.3 GB.

| run | time (6 processes in all) | result |
|---|---|---|
| two | 30 min | D_2 3.9728; rules within 3e-5, M within 1e-5 |
| survey | 15 min | one leading root each for l 5 and 10 near the interpolation |
| edge | 50 min | D_3 3.6735, D_4 3.6040, D_6 3.5550, D_8 3.5352, each within 0.0005 of the first program's |
| blind | 50 min | D_5 3.573, D_10 3.524 (forecast above) |

Memory: two 3 x 1 GB and survey 3 x 1.5 GB together; edge and blind 5 x 1.8 GB at most.

## Edge and blind runs with the matrix secant (written 15:03 UTC, before they start)

One solve now takes 53 s (J 20, 0.6 GB) and 95 s (J 24, 0.8 GB); J 28 and 32 about 200 and 350 s, at most 1.6 GB.
edge (24 jobs, 4 processes): 70 min.  blind (12 jobs, 4 processes): 80 min.  D values as forecast above.
Memory: at most 4 x 1.6 GB + 2 x 1.3 GB = 9 GB.

17:04 UTC, holes by the second program (walk in D, l = 3 from 4, l = 4 from 3.7, J 16 and 20, one process): about 55 min, under 1 GB. l = 3 matches the first program to 2e-3 where its constraints pass (D <= 4.5), and ends near -1.357 + 0.72i at D = 6. l = 4 reaches -2.18 +- 0.05 at D = 6 or loses the root on the way (the first program finds no clean l = 4 mode from D = 4.5 up).

17:26 UTC, holes again (l = 3 one job per D from the first program rate, l = 4 walked, J 16 and 20, 2 processes): 40 min, 1.5 GB. l = 3 within 0.01 of the first program up to D = 6.

17:33 UTC, forms (l = 1, 2 at D 3.7 in three center forms, then the K_x-divided form at the two D around each zero; 1 process): 45 min, under 1.5 GB. The divided form agrees with the other to 1e-4 at every zero; the fixed step of cone_match.py gives a wrong l = 2 rate at D 3.7.

17:55 UTC, all tables again with cone_match center form (edge 3 processes; l = 5 one; two, vary, forms, holes one after another in one): edge 70 min, l = 5 60 min, l = 10 after edge 45 min, chain 100 min; memory under 9 GB. Every D_l within 5e-5 of the _k tables; residuals not imposed at most 1e-2; l = 4 walk keeps the leading mode and meets the first program at D = 4.25 to 0.05.

19:05 UTC, scored: edge 24/24 and l = 5 7/7 done at 19:05 (70 and 60 min forecast, 70 and 70 taken); two, vary, forms done. Next: l = 10 (7 jobs, 3 processes) 55 min, 8 GB; the four checks beside it 20 min: plain run passes and each of coupling, cone, start exits 1 with a FAIL line.

19:35 UTC, scored: l = 10 beside the checks. Checks: the plain run passed, coupling, cone and start printed FAIL lines; their exit codes were not captured (the script read date's status), so they are run again after l = 10. Holes, one process: 65 min.

19:54 UTC, scored: l = 10 7 jobs, first 6 in 49 min at 2.8 GB each (55 min, 8 GB forecast). Checks again with the fifth mutation (form), 25 min: none exits 0, the four mutations exit 1.

20:17 UTC, the second growing mode followed up in D (l = 8 at J 28, six D; l = 10 at J 32, four D; 2 processes): 30 min, 5 GB with the holes. l = 8 meets the first program at D = 3.55 (-0.194 + 1.781i); both modes have Re < 0 above their D_l: the second l = 10 one is negative at D = 3.52.

## Second mode, second run (21:40 UTC)
The first run is void: the walk held D 3.50 twice and started D 3.51 from twice the root.
Result expected, from the first program's two points (3.50, 3.55) for l = 8, Re -0.061 and Im +0.26 per 0.01:
3.51 0.05+0.73i, 3.52 -0.01+1.00i, 3.53 -0.07+1.26i, so it stops growing near D 3.518, below D_8 = 3.535.
l = 10 the same way: Re at or below 0 by D 3.52, below D_10 = 3.524.  Time: 35 min on 2 processes.

## l = 4 above D 4 at 24 and 28 harmonics (21:42 UTC)
Result expected: 24 and 28 agree to 1e-3 in lambda through D 5.5 and the residual is below 1e-2; 5.75 and 6 may not.
Time: 40 min on 2 processes.

21:53 UTC, scored: second mode, 8 and 13 min on 2 processes (35 forecast).  l = 8: 3.51 0.053+0.748i,
3.52 -0.008+1.016i, 3.53 -0.070+1.278i, within 0.02 of the forecast.  l = 10: Re -0.046 at 3.52, as forecast.
Holes by the second program: l = 3 within 3e-3 of the first program up to D = 6 (0.01 forecast).  The l = 4 forecast
of -2.18 at D = 6 is not met: the walked root has Re near -5 or -4 there.

## The other l = 4 root (22:24 UTC)
Result expected: the root followed from D = 6 stays with 16 and 20 harmonics within 1e-2 and the residual below 1e-2 down
to D = 5, and lies above the walked root in Re.  Whether it is the leading one is not decided by this.
Time: 25 min on 3 processes.

23:03 UTC, scored: l = 4 at 24 and 28 harmonics: agree to 2e-5 at D 4.25 and 4.5, not from D 4.75 up (to 0.14,
residual to 2e-2); forecast not met.  The other root: D 6 holds (-2.196+0.587i), following it down in 0.25 steps lands
on far roots; forecast not met.  Next: l = 4 at D 5 to 5.75 from starts along the first program's nearly kept values,
10 min on 5 processes; expected a root at D 5 near -1.85+1.6i.

23:23 UTC, scored: seeded l = 4 at D 5: -1.837+1.733i (-1.85+1.6i expected).  It replaces the line above on
the -2.18 forecast: the walk had left the slowest root at D 4.75, and the slowest found at D 6 is -2.196+0.587i, within
the +-0.05 forecast at 17:04.  The 25 min for following the root down was 39 min and gave nothing.
