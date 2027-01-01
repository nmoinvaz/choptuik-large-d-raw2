# Forecasts (written before the runs, scored after)

## Stage 1 (22:45 UTC, 31 Dec 2026)
- st2.py 4 4 20 18: one Newton step, h within 1e-8 of 7.505759549. Scored: h 7.505759546, 76 s. Met.
- Second grid (28 pieces, 20 points), solution 4 at D 4 and solution 5 at D 7 and 6.6, two grids each: 2 to 4 steps each,
  5 to 15 min, h within 1e-7 of the stored half period (Delta/2 of hp/data/solutions_all_D.csv).

## Stage 2 (22:55 UTC)
- Solution 6 at D 8.25, 8, 7.4 from in/s6/start_D.rts, grids 20 pieces N 18 and 28 pieces N 20, EPS 1e-3 as for solution 5:
  1 to 4 Newton steps, under 10 min each, h within 1e-6 of Delta/2 of the stored row (starts match those rows to 1.5e-8).
  Risk: extra multipliers at the light cone make a step fail; then raise pieces or EPS.

## Stage 1b, after t5's correction (22:58 UTC)
Stages 1 and 2 above (ridge, EPS 1e-3) are void as period checks: h moved by under 1e-7 from its start, so they only repeat it.
- Solution 4 at D 5 and solution 5 at D 7, 28 pieces, N 20, rtol 1e-12, EPS 0, h started at 0.999, 1, 1.001 times the stored one (st3.py):
  forecast: not decided. The three h differ by more than 1e-5 (the starts are 0.1% apart, and the closing matrix has a direction at 1e-10),
  or Newton stalls. Time 10 to 40 min per run. If they do agree to 1e-9, solution 5 at D 7 gives h = 4.13914309 +- 2e-8.

## Stage 1c (23:20 UTC)
- cond.py: singular values of the closing matrix for solution 5 at D 7 with 14, 20, 40, 56 pieces. Forecast: sigma_min rises with pieces
  by under a factor 10 from 14 to 56 and stays under 1e-11, so double cannot decide h at any piece count.

## Stage 3/4 forecast of the periods (made 2026-12-31 23:15 UTC, script prog/forecast67.py, output r3/forecast67.txt)
Period (full, Delta) of solution 6 = s5 + 2(s5-s4) - (s4-s3); solution 7 = s6 + 2(s6-s5) - (s5-s4); spline of each CSV
solution in ln(D-2). Hindcast against the stored rows: solution 6 errors -0.0005 to +0.0016 over D 7.4-10, growing as D falls.
Forecast for solution 6: D 7.2 9.249, 7.0 9.657, 6.8 10.104, 6.6 10.595, 6.4 11.135 (each +0.002 to +0.004 high, from the trend of the bias).
Forecast for solution 7: D 9.0 7.589, 8.6 8.083, 8.2 8.653, 7.8 9.318, 7.4 10.102 (it uses the stored solution 6 down to 7.4).
Neighboring steps between solution periods are nearly equal below D 7 (s4-s3 vs s5-s4 differ by under 1%), so a walk point whose
period leaves the forecast by more than 0.01 is suspect.
Not scored yet: no decided period for solution 6 exists (float64 does not decide h, see r3 cond logs).

### Stage 1c scored (23:25 UTC, r3/cond2_5_7_*.log, solution 5 at D 7)
| pieces | N | T | sigma_min | kappa_h |
|---|---|---|---|---|
| 14 | 18 | 2105 | 2.8e-13 | 3.6e10 |
| 40 | 20 | 6804 | 9.1e-15 (at the float64 floor) | 3.4e11 |
Forecast: sigma_min rises by under 10x from 14 to 56 pieces and stays under 1e-11. Result: it stayed under 1e-11 but did not rise;
it fell (more pieces add null directions in the core). More pieces do not condition the closing matrix. 56 pieces still running.

## Stage 1d: flow_period (double-double Rust) on solution 5 at D 7 (made 23:35 UTC)
Three solves, 20 pieces, default grid, h start at dh = 0, +0.1% and -0.1% (dh = +-0.004139), 2 threads each, under 10 minutes.
Forecast: all three converge (exit 0) in under 10 steps; final h equal to each other within 1e-9 and within 1e-7 of the stored 4.139143092
(the stored one has 12 digits and a Python-flow error). If the +-0.1% starts do not return to the same h, the case is undecided and I stop.
Not made: a forecast of the h digits beyond 1e-9.

### Stage 1d scored (23:57 UTC, r4/g1-g5, flow_period, double-double)
Forecast: three solves converge in under 10 steps, h equal within 1e-9. Result: 1 of 3 converged in 10 steps, the other two needed 2 more
steps (dh 0 and -0.1% had not finished); after them the three periods of solution 5 at D 7 are 8.278286185286(6/3/9), spread 8e-13.
Solution 4 at D 5: 11.16955146076 (coarse grid, +-0.1% starts agree to 1e-14) and 11.169551460686 on two finer grids (6.5e-14 apart).
A 28-piece start made directly from the stored state failed (series residual 0.2); 28 pieces from a solved 20-piece file converged.

## Stage 2: solution 6 at D 8.25, 8, 7.4 (made 23:58 UTC)
Fine grid n0=26 nn=30 nf=22 k=60, 20 pieces, dh 0, 2 threads each, about 3-5 min.
Forecast: converge (exit 0); periods within 2e-9 of the CSV (7.595979264851, 7.927955356294, 8.874014998613); the first
iterate moves the start's period by under 1e-7 (the .rts states are M 96, so their error enters as the start's error).
