# sph4 forecast: nonspherical modes of solution 2 at D = 4, written 2027-01-01 15:58 UTC before any run at D = 4

From the stored lines at D = 3.93125 and 4.13125 (nonspherical_second_rows.csv, waves_higher_rates.csv), linear in D.

## Rates

| type | l | growing modes | Re lambda | ground |
|---|---|---|---|---|
| scalar | 2 | 2 | 0.61, 0.27 | +0.635/+0.315 at 3.93 (marginal), +0.552/+0.197 at 4.13 |
| scalar | 3 | 2 | 0.48, 0.27 | +0.535 (marginal)/+0.334, +0.375/+0.144 |
| scalar | 4 | 2 | 0.38, 0.22 | +0.461/+0.314, +0.229/+0.055 |
| scalar | 6 | 0 to 2 | below 0.2 | test field at l = 8 ends between 3.93 and 4.13 |
| scalar | 8 | 0 | - | same |
| vector | 2 | 1 | 0.36 | +0.250 at 4.13, +0.096 at 4.53 |
| vector | 3 | 1 | 0.28 | +0.159 at 4.13 |
| vector | 4 | 1 | 0.19 | +0.062 at 4.13 |
| test | 2 | 1 | 0.358 | stored line through 3.83, 3.93, 4.13 |
| test | 3 | 1 | 0.29 | +0.175 at 4.13 |
| test | 4 | 1 | 0.25 | +0.340 at 3.93, +0.073 at 4.13 |

## Filter

- Every scalar mode passes at x_min = 0.0016 or 0.0008. Confidence 50 %: at 3.93 three modes miss the bar by 1 to 5.

## Time (4 processes, one thread each, on a shared M3)

- One scalar run, 14 vectors, x_min 0.0016, three checks: 1 to 2.5 h per l.
- All scalar, vector and test runs with the 28-vector count: 6 to 9 h.
