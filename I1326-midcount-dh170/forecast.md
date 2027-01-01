# Forecasts for the growing modes between D = 8 and D = 20 (written 2027-01-01 10:46 UTC, before any solution at D > 7.5)

Basis: `solver/inner_conv/data/large_d_rates_meet.csv` (Table VI of paper/family), `solver/rt/data/rt_modes.csv` (stored rates of
solution 2, lambda column), `solver/inner_conv/data/mode_finite_dd.csv` and `solver/newmath/chain_finite_rates.csv` (stored
rates at D 24.5 and above).

## F1. The count

2k - 1 growing modes at every state: 3, 5, 7, 9 for solutions 2 to 5, at D = 9, 10, 12, 14, 16, 18, 20 (a complex pair counts
as two). Stated as failed when one state has another count on both grids.

## F2. Which side of the meeting

The slowest pair meets (real below, complex above) at D = 19.229, 25.697, 32.262, 38.994 for solutions 2 to 5. So on the grid
of this task only solution 2 at D = 20 has its slowest pair complex; at D <= 18 it is real. Solutions 3 to 5 have their slowest pair
real at every D <= 20.

The stored rows above D 24 show more: solution 3 at D 24.48 has the pair 2.757 +- 0.897 i, solution 4 at D 30.5 two pairs
(3.198 +- 1.611 i, 2.597 +- 0.882 i) and solution 5 at D 35.5 three pairs, while all modes are real at D = 4. So the faster
pairs must also merge, at a lower D than the slowest one, and some of those merges lie in the gap. Extrapolating the square of
the imaginary part of each pair linearly in D from the lowest stored rows (which underestimates the merging D, since the
slopes grow as D falls) gives these merging D, with a range of half the estimate's distance to the nearest stored row:

| solution | pair, from the slowest | stored Im^2 at lowest D | estimated merging D |
|---|---|---|---|
| 2 | 1 | table | 19.229 |
| 3 | 1 | table | 25.697 |
| 3 | 2 | 0.805 at 24.48 | 10 to 14 |
| 4 | 1 | table | 32.262 |
| 4 | 2 | 0.777 at 30.54 | 16 to 20 |
| 4 | 3 | 2.595 at 30.54 | 10 to 14 |
| 5 | 1 | table | 38.994 |
| 5 | 2 | 0.716 at 35.5 | 19 to 26 |
| 5 | 3 | 2.377 at 35.5 | 13 to 19 |
| 5 | 4 | 5.078 at 35.5 | 8 to 12 |

Forecast of the number of complex pairs (each counted once) among the 2k - 1 modes:

| solution | D = 9 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 3 | 0 | 0 | 0 to 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 to 1 | 1 | 1 | 1 | 1 to 2 | 2 |
| 5 | 0 to 1 | 1 | 1 to 2 | 2 | 2 to 3 | 3 | 3 |

Solutions 3 to 5 therefore change from all real to partly complex inside the gap; the count of complex pairs rises
with D and never falls. Counted as failed when a state lies more than one column away from its row.

## F3. Continuity

Each rate joins the stored curves on both sides without a break: the real rates of solution 2 at D = 9, 10 and 12 to 18 lie
within 1 % of the smooth interpolation (monotone cubic in ln(D - 2)) through the stored rows of solution 2 in rt_modes.csv
(D 4.13, 8, 12, 13.18, 13.92, 16.27; at D = 8 the stored rates are 1.2132, 1.9200, 2.8835). The slowest rate rises with D and
the fastest falls, for every solution, in the gap. Two rates of one solution meet only at a merging D (no crossing of real
rates). For solutions 3 to 5 no number is forecast, since nothing is stored between D = 7.5 and D = 24.5.

## F4. Known cases (stage 1)

Solution 2 at D = 8 and D = 18.058 reproduce the stored rates to 1 % (the stored ones are at most M 32 of RT's form).
Solution 2 at D = 18.058 has real rates 1.5623, 2.2378 and a third one not stored.

## F5. Periods and cost

The periods solved with the flow program equal `hp/data/solutions_all_D.csv` within its stated errors wherever that error is
below 1e-7; where it is larger (the series rows of solution 3 to 5 at D 12 to 20, errors 1e-8 to 1e-6) the flow period is
within 3 times the stated error. Growth rates converge on two grids to 1e-3 at D up to 20. Cost per state: 1 to 3 hours of
the Newton solves when the step in D is 0.5 or less, 2 to 10 minutes per grid for the rates. A state at D = 20 is not too dear
for solutions 2 to 4; solution 5 at D = 16 or more may fail to converge (nearly singular cone part), which would stop that chain.
