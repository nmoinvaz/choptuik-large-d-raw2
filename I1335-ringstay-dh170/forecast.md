# forecast.md: #1335 ring_stay (written before any ray above the end of a new state is run)

## Run-time forecast (before the forecast run)
`ring_stay.py forecast --sol=1` (N 1600, K 6, three D, 5 states) and `--sol=2` (4 states, two D) in parallel, one thread each:
about 12 min and 9 min (rk4 costs 15-22 s per call at N 1600; one call per state per step).

## Scored forecast (exactly one): F_P, the return map extended in D from the states at or below the end
- P(z; D) - z at any z and D above the end is the polynomial in D of degree 3 through P(z; D_i) - z at the last 5 states (solution 1; D 3.45752 to 3.46221) or the last 4 states
  (solution 2; D 3.73125 to 3.73925), each by one RK4 of the state's own background. Nothing above the end enters.
- The ray starts at the stable ring of the last state below the end (solution 1: (0.3646838, -0.867254) at D 3.46221; solution 2: (0.2971396443, -0.6103331324) at D 3.73925)
  and is iterated K = 6 half echoes. Count = half echoes to |x - x0| = delta by linear interpolation (ring_end.half_echoes_to).
- Window and degree were chosen on a backtest at the development D of the first table (3.46276 ... 3.6), where (5, 3) and (4, 3) agree with the rays to 3 digits (RK4 400, K 9).
  The blind D were not looked at when choosing.
- delta: 0.1 for solution 1. Solution 2: 0.1 x L_2 / L_1 = 0.0391, L = |f''/f'''| at the double zero of the cubic of the rings at D_end (solution 1 0.07964, solution 2 0.03115).
- D_end by the rule (all pairs below the end, sep^2, trace difference squared, trace sum minus 4 each as c1 u + c2 u^2, global scan then golden section):
  solution 1 3.462678 (9 pairs), solution 2 3.741223 (4 pairs).
- Bar: 5 % where D is within 0.01 of D_end, 10 % beyond; relative to the ray's count at the same RK4 1600 and 160 nodes.
- Targets: solution 1 at D 3.4685, 3.483 and 3.49 (the walk's second target landed at 3.483, not 3.4825, step 0.008); solution 2 at D 3.74525 and 3.75.
- Not scored (reported beside): leapfrog of the cubic of the rings with the old start, the half start and the first-order first step.

## The forecast (run 04:41 to 04:50 UTC; forecast_sol1.csv, forecast_sol2.csv, from `ring_stay.py forecast --sol=k --out=...` at RK4 1600, K 6; run time forecast was 12 and 9 min, took 9 min each)

The scored one is the column `map`. Solution 1, delta 0.1, D_end 3.462678:

| D | D - D_end | map (scored) | old start | half start | first-order start |
|---|---|---|---|---|---|
| 3.4685 | 0.00582 | 2.794 | 2.201 | 2.788 | 3.017 |
| 3.483 | 0.02032 | 1.719 | 1.167 | 1.641 | 1.961 |
| 3.49 | 0.02732 | 1.429 | 1.055 | 1.369 | 1.618 |

Solution 2, delta 0.03911, D_end 3.741223:

| D | D - D_end | map (scored) | old start | half start | first-order start |
|---|---|---|---|---|---|
| 3.74525 | 0.00403 | 2.009 | 1.274 | 2.001 | 2.094 |
| 3.75 | 0.00878 | 1.347 | 0.999 | 1.271 | 1.547 |

Bars on the scored column: solution 1 at D 3.4685 within 0.01 of the end: 5 %; D 3.483 and 3.49: 10 %. Solution 2 at D 3.74525 (0.004 from the end): 5 %; D 3.75: 10 %.
The "old start" column is the leapfrog of the cubic of the rings with the old V = 0 start (the 31 % miss of the old table); the last two are not scored.
At D 3.74525 the scored count is 2.009 because |x - x0| is 0.0366 at the second return and 0.3017 at the third, so it sits next to the integer 2 where the interpolation changes slope.
A ray that leaves the domain (x outside (XLO, 1)) between two returns has a low and a high end (ring_end.half_echoes_to); the score uses the low end and says if the high end changes the verdict.
