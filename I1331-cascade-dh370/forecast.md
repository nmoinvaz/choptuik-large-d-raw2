# Forecast (written 2026-12-31 before the runs of stages 2-6)

Written before any evolution run. Scored in REPORT.md.

| item | forecast |
|---|---|
| step 1: extra multiplier from the end point | rate 1 (task text); the first spectrum shows 0.339 instead, so my forecast is 0.339 (flow) = 0.3416 (rt_modes, D 4.13) within 2 % |
| step 2: undisturbed solution 2, deviation grows at | 2.88 +- 0.05 per unit s |
| step 2: half periods before the deviation reaches 0.1 | 2 (range 1 to 3), from a start error of 1e-8 to 1e-9 |
| step 3: all 24 angles end in horizon or dispersal | yes for at least 20 of 24; the rest leave the frame |
| step 3: both outcomes occur on the circle | yes, at least 2 borders |
| step 4: half period of the field at the center on the border | 1.7227 within 3 % |
| step 4: number of half periods visible | 3 (range 2 to 5) in float64 |
| step 5: solution 2's half period 3.848 visible on the way from solution 3 | yes, for 1 to 2 half periods |
| control: solution 1, both signs of eps | one collapses, one disperses |

## Added 2027-01-01 01:41 UTC (round r2, before the runs)

Solution 1 control with the mode of rate 0.614 (shift of u) added at size b, amplitude bisection along v1, 60 bits:
the dwell should end near s = ln(1/b)/0.614 plus a constant of about 1 to 2, so b = 1e-2 ends near 8 to 9 and b = 1e-1 near 4 to 5.
If the end clocks stay near 11 to 12 for both, the mode is not the growth of an apex offset and the earlier reading of b is void.
Solution 2 with x2 = -1e-4 and -1e-6 (x1 tuned): the same drifting state as at -1e-3 and -1e-5, with an end clock above 15.
