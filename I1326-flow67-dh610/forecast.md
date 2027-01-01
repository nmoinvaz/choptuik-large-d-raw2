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

### Stage 2 scored (00:42 UTC, r5/g3-g5; fine grid n0=26 nn=30 nf=22 k=60, 20 pieces, cfl 5)
Forecast: converge, periods within 2e-9 of the CSV. Result: D 8 7.927955356295 (CSV 7.927955356294), D 7.4 8.874014998612 (CSV 8.874014998613), both
within 1e-12. D 8.25: 7.59597908383 against CSV 7.595979264851 (error column 4.6e-7): 1.8e-7 off, inside the CSV's own error. Starts from the .rts
(deg-10 cone fit) did not converge (series residual 0.2-0.5); starts from the Python-flow .npz with a degree-16 cone fit did.

## Stage 3: walk of solution 6 below D 7.4 (made 00:45 UTC)
Predict a start by the quadratic in D through the three nearest solved points, solve on the fine grid with 6 threads, step 0.2 in D
(7.2, 7.0, 6.8, 6.6, 6.4, 6.2, 6.0), about 5 min each. Forecast (from the s3-s5 extrapolation, r3/forecast67.txt, less its bias of about +0.003):
period 9.246, 9.654, 10.10, 10.59, 11.13, 11.72, 12.37 each within 0.01. Expect the walk to fail first where the start's h is off by more than
0.1% (the quadratic's error at step 0.2 is about 1e-4 in h) or where the cone series needs more terms than k=60.

### Stage 3 first attempt scored (01:22 UTC)
Walk by the quadratic in D at fixed X, step 0.2: failed at D 7.2, 7.6 and 7.8 (residual stalls near 1e-2; the start's period was 3e-3 off). Step 0.1
at D 7.5 converged after 11 steps (residual 2e-11 at the end, 734 s): period 8.69951069. Forecast there: 8.7008 - 0.0016 = 8.6992; got 8.6995 (+0.0003).
Lesson: the quadratic at fixed X mixes cores of different size (t5's finding); use predict at equal core size (branch wip/i1326-flow5, c70f34d2e).

## Stage 3b: walk with predict at equal core size (made 01:23 UTC)
Binary fp2 (branch tip 3d3b64a71), three nearest solved points, steps 0.1 down: 7.6 (by interpolation, against CSV 8.532258085112), 7.3, 7.2,
7.1, 7.0, 6.9, 6.8, 5 threads, about 6-12 min per point (t5's jobs share the machine).
Forecast (s3-s5 extrapolation less about 0.002 bias): 7.3 9.056, 7.2 9.246, 7.1 9.446, 7.0 9.654, 6.9 9.873, 6.8 10.10, each within 0.005.
Forecast of the start: residual below 1e-2 at every point, Newton converging in under 12 steps. D 7.6: within 1e-9 of the CSV.

## Stage 3c: predict with c = min(th, -1) (made 01:58 UTC, t5's forecast)
Series residual of the start at D 7.45 (from D 7.5 and 7.4) falls from 1.5e1 to below 1e-2; the start at D 7.6 and 7.3 can be evolved.
Control: cmin=-0.3 with a shift of 0.1 or more is refused by predict (sum of absolute terms above 0.8).
Scored 02:12 UTC: series residual at D 7.45 start 6.1e-4 (below 1e-2, as forecast); one Newton step took it to 5.2e-6 (655 s with t5's jobs sharing the machine). Control: cmin=-0.3 with sources 7.5, 7.4, 8.0 at D 7.7 is refused (exit 101, sum 0.825 > 0.8). Note that cmin is a floor: th itself was -0.42 there, so c stayed -0.42.
Stage 3d walk 7.6 7.3 7.2 7.1 7.0 6.9 6.8 with the patched predict (fp4), started 02:12 UTC. Forecast: every start residual below 1e-2, each point converging in 15 steps, 8-15 min per point at 5 threads; periods as in stage 3b.

## Stage 4: predict against the stored periods, D 7.6 and 7.8 (made 03:01 UTC, after t5's plan change)
Finding first: the stage-3d D 7.6 run (predict d=7.6 from 7.5, 7.4, 8.0; start period 8.53174) reached residual 6.6e-7 in two steps at period 8.5321208, 1.4e-4 below the stored 8.532258085112 (error 2e-10). The earlier D 7.6 run from 7.5 alone (s6c) ended at 8.577358 with residual 5.8e-6 after 15 steps. A falling residual does not fix h.
Now: predict d=D from the three nearest solved points, solve at d=D with h fixed at the stored period / 2 at the start (7.6: 8.532258085112; 7.8: 8.217893361082), fine grid, 3 threads each, both at once.
Forecast: the start residual is about 1e-2 as before; the residual reaches 1e-12 or below within 15 steps (about 75 min each under the present load); the solved period stays within 1e-8 of the stored one. If it drifts by more than 1e-6, the run is void as a period and I report the drift.

## Stage 4 scored (04:50 UTC 1 Jan)
Forecast (03:01): residual <= 1e-12 within 15 steps, period within 1e-8 of stored, void if drift > 1e-6.
Result: D 7.6 residual 1.4e-12 at it 3, 5.9e-25 at it 4, period 8.53225808510973 (stored 8.532258085112, -2.3e-12). D 7.8 residual 1.3e-11 at it 4, 1e-23 at it 5, period 8.21789336107958 (stored 8.217893361082, -2.4e-12). Both met. The period wandered by up to -1.4e-3 (7.6) and -3e-3 (7.8) on steps 1-3 and came back to the stored value.
Stage 3d walk entry: the walk was stopped on instruction at D 7.6; not scored.

## Stage 5 (04:50 UTC): +-0.1 % h starts at D 7.6 (s6f), fine grid, cfl 5
Forecast: each returns to 8.5322580851097 within 1e-11 in <= 8 steps (about 16 min per step, 2 threads, about 2 h). Void if either stops at another period.

## Stage 6 (05:50 UTC): solution 7 at stored D 9.3, coarse grid (n0 20 nn 24 nf 18 k 50, x1 0.1 xs 0.3), start from the converted state (Python flow state residual 1e-8, series residual 1e-1)
Forecast: the residual falls below 1e-10 within 12 steps (10 min each, 2 threads) at a period within 1e-6 of the stored 7.260914408873; period on the way drifts by up to 1e-2 as solution 6's did. Void if it stops at another period or the residual stalls above 1e-6.
Stage 6 scored (06:05): not met. The D 9.3 coarse solve stalled: steps 0.125, residual 3.9e-2 -> 3.4e-2 -> 3.0e-2 in 3 steps, period drifting to 7.2553 (stored 7.2609). Stopped.

## Stage 7 (06:06 UTC): x7 D 11.75 coarse (x1 0.1 xs 0.3), same kind of start
Forecast: full steps (>= 0.5) from step 1 and residual below 1e-8 in 10 steps, period within 1e-5 of the state's 5.443203075. Void if steps stay below 0.2 as at D 9.3.
Stage 7 scored (06:25): D 11.75 with x1 0.2 (default) panics; x1 0.1 xs 0.3: step 0.022, residual 1.3e-1 (not met); x1 0.05 xs 0.2: series residual 2.8e-3 -> 1.2e-5 with step 1.0, period 5.44320323 (state 5.443203075) (met). The cone series needs a narrower range for solution 7.

## Stage 8 (06:25 UTC): x7 D 9.3 and D 11.75 coarse with x1 0.05 xs 0.2
Forecast: both converge to residual 1e-10 within 10 steps (10-20 min each). D 11.75 period within 1e-6 of 5.443203075 (its state's own); D 9.3 within 1e-6 of the stored 7.260914408873. Void if the period stops elsewhere.
Stage 5 scored (06:57): +-0.1 % starts at D 7.6 (h 4.2704, 4.2619) converged in 4 steps to 8.5322580851097177 (+) and 8.53225808510974 (-), residual 2e-25; first run 8.53225808510973. Met (spread 1.8e-14).

## Stage 9 (06:58 UTC): D 7.6 on the second grid (n0 28 nn 36 nf 26 k 64 pieces 24), from the first grid's solution, 3 threads
Forecast: converges in <= 5 steps (about 40 min each at this load) to within 1e-11 of 8.5322580851097, as D 8.25's second grid did (1e-11 off). Void if it lands more than 1e-9 away.
Stage 8 partial (07:05): D 11.75 solve stopped: steps 0.125-0.25 and the period drifting from 5.44320 to 5.4311 in 3 steps (not met; basin not held by the start). D 9.3: steps 0.125, 0.25, 0.5, residual 2.1e-3 -> 1.35e-3, period 7.26091-7.26093 (stored 7.260914409); still running.
D 7.8 +0.1 % start (h 4.1130) added 07:05, 1 thread: forecast converges to 8.2178933610796 within 1e-11 in <= 6 steps; void if not.
Stage 8 scored (07:45): D 9.3 coarse, max 0.3: residual 1e-1 -> 1.2e-7 at step 5, then steps of dh +-2e-4..3e-1 (period 7.26049, 7.26097, 7.2796); it did not settle in 8 steps (not met: forecast residual 1e-10 in 10 steps).

## Stage 10 (07:45 UTC): D 9.3 again from the start, coarse, max=0.003 (each step moves fields and h by at most 0.003)
Forecast: the residual falls below 1e-6 within 10 steps with h inside 7.2609 +- 3e-4 all the way, then below 1e-10 by step 20. Void if h leaves that band or the steps drop below 0.1 for 5 steps.

## Stage 11 (07:58 UTC): D 7.8 minus start (h x 0.999) and second grid (pieces 24), fine grid, from the converged first-grid D 7.8 state
Forecast: both end within 1e-11 of 8.217893361080 (first run 8.21789336107958) in 5 steps, as D 7.6 did (+-0.1 % starts 2e-14, second grid +2.8e-12). Void if the period at the end differs by more than 1e-10.
Stage 10 note: D 9.3 max=0.003 restarted 07:45, still on its first step at 07:56 (about 15 min per step at 2 threads, so the forecast of 10 steps needs 2.5 h).

Stage 10 scored (08:52): not met. D 9.3 coarse with max=0.003 repeats the max=0.3 run step for step to it 6 (residual 3.4e-4 at it 4 with h at 7.260920, 1.15e-7 at it 5 with h at 7.260491, 4.6e-7 at it 6); at it 7 the Newton step asks dh = +0.313 for a residual of 1.8e-7, so the closing matrix's h direction is lost in the coarse grid's noise (ratio 1.7e6). Stopped 08:51.
Stage 11 partial (08:51): D 7.8 second grid it 0: 8.21789336108232, +2.3e-12 from the stored period, residual 1.1e-4 -> 1e-17 in one step: met so far. D 7.8 +0.1 % it 1: residual 2.4e-7 at period 8.217880; -0.1 % it 0.

## Stage 12 (08:55 UTC): D 9.3 on the fine grid (n0 26 nn 30 nf 22 k 60, 20 pieces, x1 0.05 xs 0.2, 2 threads), from start_9.3.txt
Forecast: about 40 min a step, so 2 steps before 10:00. The series residual of the start (2.1e-3 on the coarse grid) is the same or lower; the test is whether the step's dh stays below 1e-3 where the coarse grid's asked for 0.3. Not expected to converge in the time left.
Stage 11 scored for the second grid (09:03): D 7.8 on 24 pieces ended at 8.21789336108232 after 2 steps (residual 6.8e-17), +3.0e-12 from the first run, +2.3e-12 from stored: met (forecast within 1e-11 in 5 steps).

## Stage 13 (09:08 UTC): D 8 of solution 6 on the second grid (24 pieces) with this build (rtol 1e-14, cfl 5), from the D 8 first-grid state (made at rtol 1e-12, no cfl), 2 threads
Forecast: one step to residual below 1e-15, period within 1e-11 of 7.92795535629452 (first run); about 45 min. Void if it ends more than 1e-10 away.
Stage 11 scored (09:52): D 7.8 +0.1 % start: 8.21789336107958 at residual 2.7e-13 after 4 steps (first run 8.21789336107958, +0 in the printed digits): met. The -0.1 % start is at residual 3.3e-9, 3 steps, still running.
Stage 13 scored (09:52): D 8 on 24 pieces, cfl 5, rtol 1e-14: 7.92795535629316 after 1 step (residual 7.2e-18), -1.4e-12 from the first run (7.92795535629452): met (forecast within 1e-11).
Stage 12 scored (09:52): D 9.3 fine grid. Step 0 was a full step (1.0) from residual 2.1e-3 to 4.3e-6, period 7.260919 (+5e-6 from stored), against the coarse grid's 0.125; but the residual then stalls at 4e-6 with steps 0.03 to 0.016, and the period drifts 7.260942, 7.260986, 7.261039 (+1.3e-4 from stored). Forecast (dh below 1e-3): not met (dh asked 3.7e-4, 7.0e-4, 1.7e-3). Stopped 09:52, 4 steps.
