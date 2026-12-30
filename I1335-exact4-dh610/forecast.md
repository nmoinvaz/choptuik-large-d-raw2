# forecast.md (written before the cone-data measurements)

Written 2026-12-30 08:56 UTC, before any Hernanz-side closing quantity is measured.

Plan: orbit start from the hp M 96 state at D 4 mapped to cone data (q, W) through the RT gauge (u = u^+, V = u^-),
refined by single shooting of the half period in float64 (Chebyshev nodes in s, Lawson-RK4 with the exact dilation
semigroup), then monodromy, Z1(k1), the block matrix for S, and K2 by second differences.

Predictions
- Orbit residual in float64 at degree 100-150: 1e-12 to 1e-10 (floor set by the e^2.9e1 growth of the majorant
  and by double rounding), not 1e-28. T at D 4 agrees with 1.0575045656374633 to 1e-11 or better.
- Z1(k1 = 300) at D 4: same order as his 3.11e-2 (within a factor 3, either way). S: 1e5 to 1e7 (his 7.84e5).
  K2: 1e8 to 1e10 (his 2.5e9), a lower estimate by differences.
- The product 4 S^2 K2 eps_needed: eps <= 1e-22 or below at D 4 (his 1.9e-28 gives 1.2e-6). Float64 cannot close it:
  4 S^2 K2 eps is about 1e7 or more at eps 1e-12.
- Trend in D: S grows by a factor 2 to 10 from D 4 to D 3.5, because A_{k-2} has norm 1/(D-3) and the c term has
  k/(k-1). Z1 at fixed k1 grows by less than 3. K2 grows by 2 to 5. Degree needed grows by 10-30%
  (decay rate of coefficients unknown at lower D; the ellipse may shrink).
- Verdict guess: D 4 and 3.9, 3.8 would close at degree about 350-400 and multiprecision (about 10 CPU hours);
  D 3.5 and 3.46 close only if the orbit stays analytic on the same ellipse, which is not measured by anything here.
Time: orbit refinement one hour of work, each monodromy 2-10 minutes.

## Step 4, written 2026-12-30 09:22 UTC, after the D 4 measurements and before D 3.9-3.46 are measured

D 4 measured at n = 50 and 120 (float64, cone_closing.py, files in r1/): scored below after the lower D are in.

Predictions for D 3.9, 3.8, 3.6, 3.5, 3.46 at n = 50, G = 35 (measured values, same method as D 4: Z1 at k1 = 40,
kmax 55; S in the norm of degrees <= n; K2 the largest single-block difference):
- Orbit coefficient decay rate (per degree, D 4: 0.50): 0.45 at 3.9, 0.40 at 3.8, 0.33 at 3.6, 0.28 at 3.5, 0.26 at 3.46.
  A rate under 0.215 would break the ell1 norm at eta* = 0.215 (the same ellipse); I expect it stays above.
- Largest multiplier mu_1 of J U (D 4: 100.15): changes by under a factor 3 over D 4 to 3.46.
- S (D 4: 3.1e3): 1.3x at 3.9, 1.7x at 3.8, 2.5x at 3.6, 4x at 3.5, 5x at 3.46.
- K2 (D 4: 7.5): 1.5x to 5x higher by D 3.46.
- Z1(k1 = 40): rises by less than 3x; a larger k1 (60-80) is needed at 3.46 to bring it under 0.05.
- Float64 orbit residual floor stays at 1e-13 to 1e-12 for every D.
- Verdict guess: closes in the measured sense at every D down to 3.46 at a degree 20-40% above D 4's.

## Before the RT runs (24x81 grids at D 4 and 3.5), written 2026-12-30 09:52 UTC

Seen already on 24x41, D 4, kappa 0.2/0.2: Z 3.7e1 at K 12, Nb 25; tail rows alone 5; Z of the pure principal-part inverse
falls like 240 / (n + 1) over n 6-36.
- Z at the largest block of 24x81 (K 12, Nb 65): 1e1 to 2e1 at D 4, not below 1. Z_tail (the columns off B) is
  what stays above 1.
- Y of the stored solution truncated to the block: 1e-3 to 1e-1 (the 24x41 value at Nb 25 is 7e-2).
- The block that would give Z < 1, read from the 1/(n + 1) trend: Nb 250 to 600, K 20 to 40 (matrix 5e4 to 2e5
  unknowns, 20 GB to 300 GB dense complex). It does not fit the 24 GB.
- D 3.5 is worse than D 4 by a factor 1.5 to 3 in Z at equal block.
- The 1e-6 control does not fire (r_- is undefined at every block, so it is not a control that discriminates there); a
  planted-size control is needed. Time per 24x81 run: 3 to 15 min.

## Scoring, written 2026-12-30 14:40 UTC (measured numbers from solver/rt/data/rt_nk_*.csv, r1/ and r4/-r5/ logs)

Cone route, first forecast (D 4)
| Forecast | Measured | Score |
|---|---|---|
| orbit residual 1e-12 to 1e-10 | 1.2e-13 to 2.6e-13 (n 50 to 120) | missed low (better) |
| T within 1e-11 of 1.0575045656374633 | h 0.006: +3.9e-9; h 0.0015: +2.6e-11; step limit: -5.6e-12 | hit only after the limit in h |
| Z1(k1 = 300) within 3x of 3.11e-2 | not measured at 300; Z1(40) 4.8e-2, Z1(45) 2.3e-2 | not tested; same size at a seventh of the k1 |
| S 1e5 to 1e7 | 3.2e3 | missed (250x under his 7.84e5) |
| K2 1e8 to 1e10 | 7.5 | missed (3e8x under his 2.5e9) |
| eps needed 1e-22 or below, float64 cannot close | eps_close 3.3e-9, float64 floor 1e-13 | missed by 13 orders |
| closes at degree 350 to 400 in multiprecision | closing level at degree 87 (fits 87.4 to 86.7) | missed |

Cone route, second forecast (D 3.9 to 3.46, n 80)
| Quantity | Forecast | Measured | Score |
|---|---|---|---|
| decay rate q at 3.9 / 3.8 / 3.6 / 3.5 / 3.46 | .45 / .40 / .33 / .28 / .26 | .480 / .480 / .462 / .444 / .445 | missed (rates higher) |
| mu1 within 3x over D 4 to 3.46 | under 3x | 2.19x | hit |
| S factor at 3.46 | 5x | 1.67x | missed |
| K2 factor at 3.46 | 1.5x to 5x | 5.6x | slightly above |
| Z1(k1 = 40) rises under 3x | under 3x | 1.5 / 2.6 / 7.8 / 13.7 / 21 x at 3.9 / 3.8 / 3.6 / 3.5 / 3.46 | missed from D 3.6 down |
| k1 60 to 80 needed at 3.46 for Z1 < 0.05 | 60 to 80 | Z1(50) 6.9e-2, Z1(60) 6.9e-3: k1 about 52 | hit (lower end) |
| float64 residual floor 1e-13 to 1e-12 | 8e-14 to 4.3e-13 | hit |
| closes at every D at degree +20 to 40% | +42% (87 to 123) | hit at the edge |

RT route (24x81, K 6 to 10, Nb 10 to 70, kappa 0.2/0.2)
| Forecast | Measured | Score |
|---|---|---|
| Z 1e1 to 2e1 at the largest block, D 4 | 4.5 (Nb 70, K 6), 5.3 (K 8, Nb 60) | missed low (better) |
| Y 1e-3 to 1e-1 | 1.7e-2 (K 6) down to 2.6e-3 (K 8) | hit |
| Z < 1 needs Nb 250 to 600, K 20 to 40 | leak falls as Nb^-1.95: Z_leak < 1 near Nb 120; tail rows < 1 near K 20 (48x41: 0.62 at K 20) | not confirmed: the Nb ~120 reading came from K 6, Nb 50-70; on 20x161 (K 8) Z stays 3.51 for Nb 100-140, set by the k direction; K 20 tail rows as forecast |
| D 3.5 worse by 1.5x to 3x | Z 1.05x to 1.4x; Y 7x; C 1.6x | missed low in Z |
| 1e-6 control does not fire | Y changes only with the 1e-6 move at distance 0; at default it does not | hit |
