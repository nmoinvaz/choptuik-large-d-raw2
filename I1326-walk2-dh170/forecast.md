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
