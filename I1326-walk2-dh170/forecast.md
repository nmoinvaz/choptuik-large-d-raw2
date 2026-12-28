# Forecasts (#1326 walk2, dh170)

## Control: solution 7 at D 12.2, M 89, 5x36+78, from the D 12.7 and 13.2 states
Written 2026-12-27 16:2x UTC, before the run.
- Period: 5.2183909357 (the earlier M 89 solve in x7.jsonl); the task bound is 5.218390946 to 1e-7, so pass.
- Memory by the note's formula: a = 180, c = 78, 3.2e-8 * 90^2 * (29.5*180 + 78*79) = 3.0 GB for the factors, peak 4.8 to 8.3 GB.
- Time at 6 threads: 300 s (the M 97 solve with 5x39+87 took 251 s for its last step on a busy machine).

Score of the first control attempt (two states, D 12.7 and 13.2, M 89): stopped by me at 37 min (2026-12-27 16:13 to 16:50 UTC) after
9 factorings, peak resident 6.9 GB at 6 threads, no period yet. Forecast was 300 s and 4.8 to 8.3 GB: time missed by more than 7x. Cause: a start from two
states (t5: the Mac mini took 3 factorings and 631 s from five or more). The control is run again from six states.

Score of the control from six states (D 12.7, 13.2, 13.7, 14.25 M 81, 15, 16), 6 threads, one solve: period 5.2183909356845 against 5.218390946
(difference -1.0e-8, bound 1e-7: PASS); 1150 s, 12 steps, 3 factorings, peak resident 7.02 GB (`time -v`, ctl/t6b.log).
Forecast 300 s and 4.8 to 8.3 GB: memory inside the range, time 3.8x over. Start 1.9e-7 off the final period.
Side-by-side test at 3 threads each: skipped on t5's order.

## Solution 7 at D 11.75 (walk, harm 15, cone 64)
Written 2026-12-27 17:2x UTC, before the run.
- Period by the polynomial in ln(D - 3): 5.443204 (5 points 12.2 to 14.25), 5.443178 (4 points). Back-test at D 12.2 from 12.7 to 14.75: +2.3e-7 miss.
  Forecast of the miss: 3e-7 (the one before was +2.3e-7 at D 12.2; the start of the control was 1.9e-7 off).
- Grid by plan.py: M 89, 6 pieces, N 298, peak 5.5 to 9.6 GB; with M 97 and 4 more points at the cone to 13.5 GB.
- Time: three solves (M 89, M 97, M 97 and more points) of about 20 min each at 6 threads (control 1150 s): 65 min.

Score, solution 7 at D 11.75 (corrected clock: forecast written 2026-12-27 17:09 UTC, run 17:10 to 17:51): period 5.4432030751329, forecast 5.443204 (5 points)
so the miss is +5.6e-7 (forecast 3e-7; the one before +2.3e-7, ratio 2.4, below the stop ratio 10). Steps: M 89 to 97 -2.9e-7 (29 times the -1.0e-8 at D 12.2,
but below 1e-6), points +6.0e-13. Time 2497 s of solves (41.6 min wall, forecast 65 min), peak 10.64 GB (`time -v`; forecast 5.5 to 13.5 GB). Start 1.8e-7 off.
No return test for 7 until the end of its walk (note: Open).

## Solution 8 at D 16.9 (walk, harm 23, cone 64)
Written 2026-12-27 17:53 UTC, before the run.
- Period by the polynomial in ln(D - 3) through 17.6 to 21: 5 points 4.02758076, 4 points 4.02755908. Back-test at 17.6 and 18.3: misses -9.7e-7 and -1.2e-6.
  Forecast of the miss: -1.5e-6 (forecast minus found).
- plan.py: M 97 (the states' M), 3 pieces, N about 172 to 188, peak 3.3 to 9 GB (the solve at 17.6 had 6.6 GB).
- Time: 3 solves, 60 min at 6 threads (17.6 took 1765 s on 6 threads at dh370).

Score, solution 8 at D 16.9 (17:52 to 18:11 UTC): period 4.0275816700721, forecast 4.02758076355 (5 points), miss -9.1e-7 (forecast -1.5e-6; the one before -1.2e-6).
Steps: M 89 to 97 +1.0e-9, points -1.0e-9 (both below 1e-6). Start 9.6e-8 off. Time 1123 s of solves (18.7 min wall; forecast 60 min), peak 6.54 GB (`time -v`; forecast 3.3 to 9 GB).
The return test is run next (back.sh), its result below.

## Solution 9 at D 21 again (solve, 80-digit tables), three solves M 89 3x40+70, M 97 3x40+70, M 97 3x44+78
Written 2026-12-27 18:13 UTC, before the run.
- Polynomial in ln(D - 3) through 22, 23, 24, 25, 27: 3.49539584 (4 points 3.49536995). The series row at D 21 is 3.495397514611 (error 2.9e-7), so the
  forecast's miss against it is -1.7e-6 and our solve should land within 3e-7 of the series.
  Forecast of the miss (forecast minus found): -1.7e-6.
- Memory: D 19 at M 97, 3x44+78 had 8.3 GB (c9.jsonl): forecast 8 to 10 GB. Time: 3 solves of about 5 min each from a converged start, 15 min.

## Solution 10 at D 20.2 (no series value: step in points twice), from one D 21 state, four solves
- Polynomial in ln(D - 3) through 21 to 24.4889 (series rows and ours): 3.80341376 (4 points 3.80338935). Back-test at 21 not possible (it is the lowest). The difference of the
  two orders, 2.4e-5, is the size of the miss to expect: forecast of the miss 1e-5.
- Memory: M 113 2x62+96: a 124, c 96: 5.4 GB of factors, peak 8.6 to 15 GB (D 21 M 113 2x56+86 had 11.7 GB). Time: first solve 4 factorings, 25 min, the next three 8 min each: 50 min.

## Solution 11 at D 25 (finishing: 113:2x56+104) and then the return test
- Series row 3.279531683 against ours 3.279531670: forecast from 26 to 30 is 3.27953106 (miss -6e-7 against ours).
- Memory: a 112, c 104: 5.9 GB of factors, peak 9.5 to 16.5 GB (the 2x50+104 solve had 14.9 GB); time 15 min plus 12 min for the return test.

Score, solution 9 at D 21 (18:25 to 18:39 UTC): period 3.4953975150669, forecast 3.49539584 (5 points): miss -1.68e-6 (forecast -1.7e-6); the series row says 3.495397514611, ours is +4.6e-10 from it.
Steps: M 89 to 97 +1.8e-11, points -1.9e-11. Start -6.0e-7 off. Time 822 s of solves (13.8 min wall; forecast 15), peak 7.63 GB (`time -v`; forecast 8 to 10 GB, below it).
The return test (back.sh) runs next, then solution 10 at D 20.2 in the same unit (w2b9).

Score, solution 10 at D 20.2 (18:55 to 19:36 UTC): NOT SOLVED. First solve (M 105, 2x50+78) from the single D 21 state (period 3.6688373174) did 9 steps (9 LU), last step 1e+00,
residual 2e+00, 2486 s, 8.4 GB; it ended at 3.6074 while the forecast was 3.8034 (the period at 22 is 3.5177, so it rises 0.15 per unit of D and the start was 0.135 away,
3.5%). The step 21 to 20.2 is too long for a start with no second state to extrapolate from. Cause stated: one state, no extrapolation; the solve walked away from the forecast.
Next: a step of half the length, D 20.6 (forecast below), then 20.2 from the two states 20.6 and 21 (extrapolated in ln(D - 3)). The three later solves of the failed run were skipped
(the run stops at the first failed grid).

## Solution 10 at D 20.6
- Polynomial in ln(D - 3), 5 points 21 to 24.4889: see fc.py below; expected miss 5e-6 (one third of the 20.2 spread); memory as above (8.4 GB for the first solve,
  peak of the run 8.2 GB resident by `time -v`); time of a converging run: 4 solves, 45 min.

Change of plan, written 2026-12-27 19:38 UTC: D 20.6 would start 1.8% off in the period, D 20.8 starts 0.8% off. The failed run was 3.5% off. Use D 20.8 (D - 3 = 17.8, 0.989 of 18) first,
then D 20.4 from the states of 21 and 20.8, then 20.2 from three states. Forecast of the period at 20.8: see the line below. A solve that fails again at 0.8% goes to D 20.9. Each failed
solve costs about 35 min; I limit the run to --it=8.

Solution 11 at D 25 (19:37 to 19:46 UTC): period 3.2795316698791, forecast (from 26 to 30) 3.27953106, miss -6.1e-7. Steps: M +1.7e-10, points -2.5e-10. Solve 576 s, 13.0 GB, peak 12.7 GB by `time -v`
(forecast 9.5 to 16.5 GB, inside). The return test with log_inputs.py back TIMED OUT at 2 h (exit 124, 13.1 GB): its Newton stops at 1e-14, the floor here is 3e-12,
so it ran 17 of its 20 iterations at 520 s each. I run it again with a stop at 1e-11, the stop of this solve's own `--tol=1e-11` (back11.py, queued as unit w2q1).

Score, solution 10 at D 20.8 (21:46 to 22:04 UTC): NOT SOLVED again. First solve ended at 3.6729 against a forecast of 3.7013, last step 2e-1, residual 3e-1, 4 steps (4 LU), 1078 s, 8.4 GB.
The start was 0.8% off in the period and the step in D 0.2: so the distance is not the cause. The one state start with no extrapolation does not converge at any step I tried (D 20.2 and D 20.8 both fail).
Cause stated: no extrapolation. The series states of 10 at D 22 and 23 ARE in raw2 (`I1326-s1011low-mm5/walk10/states/s10_D22_M89_J1320_a0.048.txt`, `s10_D23_M89_J1140_a0.048.txt`),
so the note's recipe can be followed: solve D 22 and D 23 at M 97 and 105 with 2x50+78, then D 20.2 from the three states 21, 22, 23 (solve10c.sh, unit w2s10c). Written 2026-12-27 22:05 UTC.
Forecast for D 20.2 then: 3.80341 (5 points), expected miss 1e-5 (the three states give an extrapolation, not a polynomial of five points); the start's miss is the number to watch.
The return test of 11 (back11.sh) follows in the same unit.

Solution 10 at D 20.2 from the states of D 21, 22, 23 (M 105, 2x50+78): STOPPED BY ME at 2026-12-27 23:58 UTC after 85 min of its first solve (started 22:32:47), 23 factorings and no result line,
with the cap 01:12 UTC near. D 22 and D 23 solved on the way: D 22 M 105 Delta 3.5177067551765 (series 3.517706753652, +1.5e-9), steps +2.9e-8 in M; D 23 M 105 Delta 3.3827580755688
(series 3.382758075298, +2.7e-10), steps -4.4e-10 in M. These two are not points of the table (no step in points, no return test) and are not counted. Solution 10 below 21 is NOT solved: three
runs (one state to D 20.2, one state to D 20.8, three states to D 20.2) did not converge. Cause not found.
