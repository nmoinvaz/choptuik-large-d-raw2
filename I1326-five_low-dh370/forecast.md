# Forecasts, written 2027-01-01 03:04 UTC before any run of this task

Made from hp/data/solutions_all_D.csv (solution 4 stored), flow_period.csv (solution 5 above D 4) and notes/RING_MAP.md.

## Solution 4 walk from D 4 (stored: RT values, errors 3e-9 to 3e-7)

| D | forecast period | basis |
|---|---|---|
| 3.95 | 15.2528 +- 0.001 | mean of stored 3.9 and 4 (15.5005, 15.0115), curvature small |
| 3.9 | 15.50054 +- 3.4e-7 (stored) | flow should meet the stored value within its error |
| 3.7 | 16.56764 +- 1e-7 | stored |
| 3.5 | 17.78298 +- 3e-9 | stored |

Forecast for the test: flow and stored agree within the stored errors at 3.9, 3.7, 3.5 (each |diff| < 5e-7).
Newton from the polynomial start needs 6 to 8 steps at the first grid, about 4 to 8 minutes per D on 2 threads.

## Solution 5 (the gap 5 - 4 is 3.677 at D 4, 3.308 at 4.3, 3.105 at 4.5, 2.650 at 5)

| D | forecast period |
|---|---|
| 3.95 | 19.00 +- 0.1 |
| 3.9 | 19.30 +- 0.1 |
| 3.7 | 20.65 +- 0.2 |
| 3.5 | 22.2 +- 0.3 |

- The period keeps rising as D falls to 3.5: no maximum in the range. The maxima of solutions 1 to 3 (D 3.7557, 3.1924,
  3.0675) fall by 0.56, 0.12 of D; so solution 4 is near 3.02 to 3.05 and solution 5 at or below D 3.0.
- Newton stalls below D about 3.8 at 20 pieces; 24 pieces (or 28) then needed. Hardest solve: D 3.5.

## Last pair of light rings of solution 5

- End at D 3.952 +- 0.005 (ends of 1 to 4 step by 0.2778, 0.1300, 0.0567, ratios 0.468, 0.436, so the next step is
  about 0.0245 above 3.9272). Turns of light there 3.15 +- 0.05 (turns at the ends: 0.983, 1.512, 2.026, 2.603).
- At D 3.9 both real rings of the last pair exist (trace below 2 for one, above for the other); at D 3.95 they are
  within 0.01 of meeting; at 4 the ring is complex.
- Reader test: solution 4 at D 4 and 3.9 gives the rings of its stored state within 1e-4 in x.

## Solution 5 second to fourth pairs: not forecast (not asked).

## Scoring, written 2027-01-01 05:20 UTC
- D 3.9 solution 4 (G1 walk): 15.5005447193174 against stored 15.500544719397, |diff| 8e-11 < 3.4e-7. Forecast met.
- D 3.9 solution 5 (G1 walk, not yet accepted by the rule): 19.3247305661 against forecast 19.30 +- 0.1. Forecast met.
- Ring reader: solution 4 at D 3.9, turns to 3e-8 and trace to 2e-6 of it (forecast was 1e-4 in x; x is in another gauge, so
  turns and trace are compared).

## Forecast for the walks started 05:20 UTC
- Each G1 step takes 5 to 10 min at 3 threads down to D 3.7, then longer; solution 5 to D 3.5 in under 2 hours if Newton does
  not stall. Stall expected at D <= 3.75 on 20 pieces (forecast above).
- Solution 5 ring pair at D 3.9: both real, turns 3.0 +- 0.1 (forecast: 3.15 at the end, which is at 3.952).

## 2027-01-01 07:05 UTC scoring, solution 5 last pair
Forecast: end 3.952 +- 0.005, turns 3.15 +- 0.05 (t5's 3.10 to 3.18).
Observed (flow G1 states, flow_rings.py): pair at D 3.93, 3.9375, 3.94; none at 3.942, 3.945, 3.95, 3.96, 3.98.
Separation^2 in X fitted linear/quadratic in D through 3.93, 3.9375, 3.94 gives an end at 3.94042 / 3.94030. Turns there about 3.249.
Both forecasts missed: the end is 0.012 below (2.4 sigma of the stated 0.005), the turns 0.10 above.
Next: solve 3.9405 and 3.941 (forecast: pair at 3.9405 or not? end 3.9403 +- 0.0003 says none at 3.9405 and 3.941).

## Forecast 2027-01-01 08:39 UTC: solution 5 rings below 3.9
Rings of solution 5 at D 3.87 to 3.69 (two jobs, about 10 min per D): the pair of the last ring exists at every D below its end, and turns rise to 3.75 +- 0.15 at D 3.8 and 4.1 +- 0.4 at D 3.7 (mean of the pair; slope from 3.25 at 3.9403 and 3.37 at 3.9 is -3 per unit D, growing). No second pair of real rings inside the net at any of these D.

## Forecast 2027-01-01 09:22 UTC: second pair of solution 5
The inner pair at X 0.005 (turns 3.64 to 3.72 at D 3.72 to 3.70, G1 and G2 agree at D 3.7) ends at D 3.74 +- 0.02 (traces sum 11 at 3.72, 17.7 at 3.70, 21.4 at 3.69: the sum reaches 4 near 3.741). Walk to 3.74 and 3.73 takes about 35 min each on 2 threads; the ring search at 3.74 finds a pair and at 3.75 it finds none (tested by guess: none).

## Forecast 2027-01-01 10:50 UTC: acceptance of solution 5 at D 3.5
G1 walk gave period 22.33467620 at D 3.5 (1343 s, 3 threads); forecast before the walk was 22.1 +- 0.3 (met, 0.23 above the center).
accept.sh 5 3.5 (hup, hdn, G2, G2 cfl25) at 4 threads: about 50 min in all; G2 agrees with G1 to 1e-9 (as at D 3.7, 4.1e-11), hup and hdn return the G1 period to 1e-10.

## Scoring 2027-01-01 11:18 UTC: D 3.5
G2 at D 3.5: 22.3346771019 against G1 22.3346762036, difference 9.0e-7 (forecast 1e-9; missed by three orders, and at D 3.7 it was 4.1e-11). The G1 grid resolves the solution to about 1e-6 here, so the quoted error at D 3.5 is that difference, not 1e-9.

## Scoring 2027-01-01 11:42 UTC: D 3.5 moved starts
hup 22.33468353174651, hdn 22.33468353174651 (agree to 1e-15), G1 walk 22.33467620358908, G2 22.33467710190996.
Forecast (G1 period returned by hup and hdn to 1e-10) missed: both return 22.3346835317, 7.3e-6 above the walk's own G1 solution, which also has
residual 3e-20. Two discrete solutions of one grid 7e-6 apart: the period is flat to that level at D 3.5 (notes/CENTER_FLIP.md 5). Quote
22.33468 with the spread over solves.

## Scoring 2027-01-01 11:53 UTC: rings below D 3.9 and the second pair
- Forecast turns of the last pair 3.75 +- 0.15 at D 3.8 and 4.1 +- 0.4 at D 3.7: observed 3.796 and 3.825 at D 3.78, 3.681 at D 3.81 (one ray), and 4.141 and 4.197 at D 3.7. Met.
  The pair "exists at every D below its end" was not seen whole: the net found only one ray at D 3.84, 3.81, 3.69, 3.66, 3.63, 3.6 (trace above ~300; a guess from the neighbor D did not find the other).
- Forecast (09:22 UTC) second pair ends at 3.74 +- 0.02 and a pair at 3.74 and none at 3.75: pair at 3.74, no closed ray of that kind at 3.745 or 3.75; fit of the end 3.7451 +- 0.0015 (flow_ends.csv). Met.
- Period of solution 5 at D 3.5 22.1 +- 0.3 (coordinator): 22.3347. Met.
- Forecast "no second pair" (made earlier, before the search went below X 0.01): missed.
