# Forecasts, each written before the runs it forecasts

## Step 1, the rate against real l (written 16:25 UTC, 30 Dec, before any solve at non-integer l)

Read before writing: notes/SCALAR_WAVES.md section 3 (at l = 1 the system H0 - H2 = (D - 4) K does not hold the shift
of the center; its three rightmost rates at D = 5 are those of the gauge changes that keep the condition,
+0.7216, +0.4132 +- 1.3101i, -0.3265), and the stored l = 2 and 3 rates.

- The two-lobed branch does not end in the shift of the center (+1) as l -> 1. At D = 5 it ends in a gauge mode of
  the condition, most likely the pair +0.4132 +- 1.3101i (l = 2 is at Im 1.14; the slope from l = 3 to 2 is +0.76
  per unit of l).
- At D = 3.85, 3.96, 4 it also ends in a gauge mode (not in a wave that both conditions share), with Re lambda > 0.
- l_0(D): l_0(3.85) 2.2, l_0(3.96) 2.02, l_0(4) 1.96, l_0(5) 1.55.
- The pair does not meet on the real axis between l = 1 and 2 at D = 3.85 to 4.
- Time: not known yet; one solve is timed first.

Time of the scan over l (written 16:22 UTC, before it starts): 14 jobs on 5 processes, about 15 s a solve at J = 16,
25 min in all; about 0.5 GB a process.

## Step 1, score so far (written 17:25 UTC)

Read from why_two_lobes.csv (lobes1): l_0(3.85) 2.209 (forecast 2.2), l_0(3.96) 2.017 (2.02), l_0(4) 1.967 (1.96),
l_0(5) not yet read (its zero sits on a jump). The pair does meet on the real axis below l = 2 (forecast: it does not).
Time: 47 min (forecast 25): the other jobs on the machine slow each solve.

## Step 3, the coupling scaled by s (written 17:25 UTC, before any solve with s below 1)

- The two-lobed branch goes over into the test wave: D_2(0) = 3.551.
- D_2(s) falls steadily with s, D_2(0.5) = 3.75 +- 0.08.
- Among the metric fields of the field equation, K carries more than half of the slope dD_2/ds at s = 1.
- The differentiated metric terms carry more of it than the undifferentiated ones.
- Time: 30 min on 5 processes, at most 0.6 GB each.

## Step 1 rerun with the step following c - x (written 18:32 UTC)

The fixed step of round 1 is not converged at l = 4 (conv_*.log); round 1's tables are void above l = 2.5. Rerun of all
14 tracks on 4 processes, 50 min. Expect l_0 unchanged to 1e-4 and rates at l <= 2 unchanged to 1e-4.

## Step 1 rerun, score (written 20:01 UTC)

l_0 moved by at most 3e-5 from round 1 at D <= 4, as forecast. Time: 72 min (forecast 50).

## Step 3, score (written 20:01 UTC)

D_2(0) = 3.5514 (forecast 3.551). D_2(0.5) = 3.6636 (forecast 3.75 +- 0.08: missed by 0.006 beyond the range).
K carries 32 percent of dD_2/ds (forecast more than half: wrong). The differentiated metric terms carry 104 percent
(forecast more than the undifferentiated ones: right).

## Step 2 and the real branches (written 20:01 UTC)

split: 8 jobs on 2 processes, 30 min; the parts add to the solved slope within 0.001 of it. branches: 2 processes, 40 min.

## Step 2, first run (written 20:53 UTC)

The control fired: l = 4, J = 20, parts against the solved slope 0.32 (split.log, exit 1).  Cause (probe_split.py,
probe_split16.log and probe_split20.log): the solved slope predicted each neighbor with a flat Im lambda, while Im
lambda at l = 4 moves by -5.4 per unit of D next to the line 3 omega.  The solver took the mirror copy at D 3.98 and 3.99,
and at J = 20 another root at D 3.95.  Rerun with the predictor taken from the step 1 tables, 45 min, all 8 within 0.01.

## Step 4, the one candidate (written 21:12 UTC, before solving any test-wave rate at l = 3, 4, 6, 8)

Reason.  Two lobes have no mechanism of their own: the rate runs smoothly from 8 lobes to 2 (step 1).  With gravity's
answer off the two-lobed shape would start to grow at D = 3.551 (step 3), and the answer lifts the rate by about 0.4.
At many lobes the added terms act along a ray like a real potential: that moves the phase at order 1/l and the growth
only at the next order.  So the lift falls as 1/L, L = l (l + D - 3).
Formula.  lambda_l(D) = lambda_test,l(D) + [lambda_2(D) - lambda_test,2(D)] L_2 / L_l.  No fitted number.
Bar.  |D_l predicted - D_l known| <= 0.01 for each of l = 3, 4, 6, 8 (known 3.673, 3.604, 3.555, 3.535).
Not blind.  The four D_l were in the task, and a rough hand estimate from the test-wave tables (ring_waves_rates.csv,
wave_second_rates.csv) already put l = 4 near 3.575, low by 0.03.  Forecast: it misses, at l = 3 and 4.  The same rough
estimate with 1/l in place of 1/L looked closer at l = 4; that law has no argument behind it and is not tested.
Time: 30 min on 1 process.

## Step 2, second run (written 21:39 UTC)

The predictor fix closed l = 4 at J = 16 (split2_void_d1e-3.log).  The J = 20 run still missed (1.8e-2): probe_bg.log
puts it in the difference step d = 1e-3, which that one job used, not in J: at d = 3e-4, 1e-4 and 3e-5 the background
part agrees to 1e-4.  Third run: J = 20 at d = 1e-4, and a job at d = 3e-4.  Forecast: all 10 within 0.01, 55 min.

## Step 4, score (written 22:24 UTC)

The candidate misses: D_l predicted 3.627273, 3.572521, 3.539003, 3.525949 for l = 3, 4, 6, 8 against 3.673, 3.604,
3.555, 3.535 (predict2.log, exit 1; why_two_predict_zero.csv).  Only l = 8 is inside 0.01.  As forecast, l = 3 and 4
miss; l = 6 misses too.  Step 4 stops here.  Time: 55 min (forecast 30).

## Accuracy, ends, window, five (written 22:27 UTC)

One process each, beside the solver checks: ends, window and five done within 1 h; accuracy within 2.5 h, the rates at
l <= 4 moving by less than 1e-4 and at l = 8 by less than 5e-3.

## Accuracy, score (written 00:46 UTC)

Took 2 h 18 min (forecast 2 h 30).  l <= 4 moved by up to 8e-5 at D <= 4 (forecast < 1e-4: right) and 2e-3 at D = 5
(wrong).  l = 6 and 8 are not converged at D = 5, l = 8 nowhere (forecast < 5e-3 at l = 8: wrong).
ends, window, five took longer than the hour forecast (ends was restarted with fewer steps).

## Step 1, the limit, score (written 01:00 UTC)

D = 5: forecast wrong.  The branch ends in the real pair +0.72156, -0.32654, not in +0.4132 +- 1.3101i, and +0.72156 is
where the shift of the center goes at g = 0 (why_two_ends.csv), against "does not end in the shift of the center".
D <= 4: ends in gauge rates with Re lambda > 0, as forecast.  The pair does meet the real axis (forecast: it does not).
