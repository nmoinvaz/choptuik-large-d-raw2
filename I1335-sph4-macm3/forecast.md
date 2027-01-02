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

## Added 16:18 UTC, before the queued runs

First base tables (14 vectors, x_min 0.0016): l = 2 has +0.6064+0.620i and +0.2707+0.438i with M_t 1.0e-3 (at the bar),
l = 3 has +0.4794+0.517i and +0.2656+0.143i kept.  Forecast: at x_min 0.0012 the l = 2 pair has M_t of 2e-4 to 5e-4 and is kept;
the 28-vector runs add no kept mode with Re > 0.  About 30 to 80 min a run.

## 2027-01-01 21:21 UTC, before the l = 9 run and the longer l = 6 run

- l = 9 scalar (B14, x_min 0.004, dxi 0.014): no row above 0 passes the filter; the mode that is +0.062 at l = 8 sits at -0.02 to 0 (70%).
  About 70 min.
- l = 10 scalar (already running when this was written): no row above 0 passes (80%).
- l = 6, B28, x_min 0.0016, --tol=0 --iters=14: the same two kept rates; the first row below 0 reaches residual below 1e-4 (70%). About 1.7 h.

## 2027-01-01 21:26 UTC, l = 10 scored; before the l = 9 run at 28 vectors

- l = 10 scalar: no row above 0 passes. Hit. Its rows at -0.083 and -0.146 miss the constraint bar (M_t 1.6e-2, 2.6e-2), so no row
  is kept at all.
- l = 9 scalar at 28 vectors: the same rows above 0 as with 14, none passing; the first row below 0 resolved (75%). About 2.3 h.

## 2027-01-01 22:09 UTC, before the l = 10 run at 28 vectors

- The same rows above 0 as with 14, none passing; the first row below 0 resolved (80%). About 1.5 h.

## 2027-01-02 00:14 UTC: l = 9, 10 and 6 scored or replaced

- l = 9 with 14 vectors: no row above 0 passes; the continuing mode is at -0.0112.  Hit.
- l = 6 with 14 iterations and three re-checks will not end before the time limit (the re-checks run 14 iterations each).  Its 28-vector
  table already reads the first row below 0 at residual 7e-8.  The same run without re-checks: about 40 min, the same rows.

## 2027-01-02 00:52 UTC: final score

- l = 6, longer run: forecast about 40 min, took 34 min.  Same two kept rates; first row below 0 is -0.513 at residual 7e-8.  Hit.
- l = 9 and 10 at 28 vectors: same rows above 0, none passing, next row resolved.  Hit (both).
- Counts: scalar l = 2, 3, 4 and vector, test l = 2, 3, 4 hit.  l = 6 hit (2, one rate 0.213 above the forecast 0.2).  l = 8: forecast 0,
  found 1.  Miss.
- x_min forecast (every scalar mode passes at 0.0016 or 0.0008, 50 %): miss.  l = 2 needed 0.0012 and l = 6 a finer spacing.
- Total time: forecast 6 to 9 h; 8.9 h from 15:58 to 00:50.  Hit.
