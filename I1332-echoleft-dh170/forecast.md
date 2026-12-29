# Forecast (written 2026-12-29 18:15 UTC, before any new run)

## Step 1 pilot: solution 2, D 26, M 32, 320 bits, groups=split, Mb 8 (the dip of solution 2)
- Time: 150 to 400 s (the stored base run took 65 s on another machine; the replays and a load of 12 on 8 cores).
- Result: |A| and |B| both between 2e-5 and 8e-5, within a factor 2 of each other, angle A to B between 150 and 180 degrees
  (the dip is a cancellation as at solutions 3, 4, 5 and 7), |A + B| = 2.08e-5 (the stored p1).

## Amendment 2026-12-29 18:26 UTC: the pilot cannot run
- Solution 2, D 26, M 32 has no cone data in the repository (`horizon_wave.py run` stops at "cone_data.csv has no data for solution 2, D 26, M 32"). No result to score. The 27 dimensions without cone data are in the raw folders only.
- Replacement: 12 cases that have cone data, two queues of 6 started 18:16 UTC (nice 10, one thread each).
- Forecast (written at 18:26, after 10 min of CPU with nothing finished): each case takes 10 to 25 min wall on the loaded machine, so the queues end between 19:30 and 20:45 UTC. Result: the new cases follow the table of the first 16: qA near omega below omega 2.9 and near 3.0 above, qB between 2.9 and 3.2 for D 20 and up.
- Score of "10 to 25 min per case": see below once the logs print.

## Pass bar and rule, written 2026-12-29 18:29 UTC before any fit (data seen so far: 16 cases of horizon_wave.csv, no fit made)
Seen before writing (a reading of the table, not a fit): qA = -ln(|A|/|m1|)/pi sits at omega + 0.1 for omega below 2.9 and at 2.9 to 3.2 above it;
q3 = -ln(|B|/|m3|)/pi is 2.1 to 2.4 at D >= 20; arg(B/A) - arg(m3 conj(m1)^3) is 10 to 32 deg at D 23 to 31 and 52 to 58 deg at D >= 34.
Rule R (inputs omega, n = D - 2, the cone's m1 and m3 (|m1|^2 = x_p to 4%, m3 is not a function of omega, n, x_p: see below)):
- |A| = |m1| (exp(-pi (omega + d)) + k)                 constants d, k
- |B| = |m3| exp(-pi q3)                                 constant q3
- arg(B/A) = arg(m3 conj(m1)^3) + f, f = f0 for n >= n0, a ramp below  constants f0, n0
- p1 = |A + B|.
Fit: solutions 1, 3, 5 only. Test: every other solution (A/B cases of 4, 2, 6 from the new rows; total p1 of 2, 4, 6-11 from cauchy_horizon.csv).
Bar (all must hold; none is loosened after seeing the test):
1. |A| and |B| of the test cases within a factor 1.5 (|ln ratio| <= 0.405) in at least 75% of them.
2. p1 = |A + B| over the test solutions' rows of cauchy_horizon.csv with D >= 20 that have cone data: median |ln(pred/p1)| <= 0.30 and 80% within a factor 2.
3. Dips: for solutions 2 to 5 the D of the predicted minimum of p1 between D 20 and 40 within 3 of the observed minimum; solution 1 has no predicted minimum below 0.6 of both neighbors.
4. Solution 1 toward D 3 is a stated failure, not scored.
5. Each check has a --mutate that fails.
Clarification at 18:32 UTC, before any fit: the rule is fitted and tested for D >= 20 only (bars 1 and 2 count test cases with D >= 20), and solution 1 at D < 20 is outside it.
The constants are fitted on the A/B cases of solutions 1, 3 and 5 with D >= 20 (fit by a grid in log space for d and k; q3 and f0 are means). Features |m1|, |m3|, chi = arg(m3 conj(m1)^3) come from the cone data of the case, or by interpolation in D within the solution for rows without one.
Prediction of solution 1 near D 25 to 36 (a gap in the table: D 25.08 and D 36.07 only): the rule has |B| = |A| near D 30 and phase chi + f0 near 200 deg, so I expect a shallow dip there (p1 below both neighbors by 20% or more); the new case 1:25.07972 will show whether A and B move that way.

Amendment at 18:57 UTC (before any fit): queue.py found no data/cauchy_horizon.csv row at M 48 for 6:20, 6:31 and 5:27.5, and solutions 2, 6 and 7 have no cone data at D >= 20 at all, so no A/B can be made for them. Test cases for bar 1 are then solution 4 only (D 23.28, 28, 34.1, 38.9 and the queued 30.54). Added for after the queues: 5:33.5:48, 5:39.6:48 (fit set, two more points on the one fitted solution-5 case) and 4:24.3571:48 (test). Forecast: 12 to 17 min each, two at a time, done by 19:50 UTC. Bar 1 is stated as it was, on the cases that can be made; the report says it tests one solution. Bar 2 counts only the rows of the test solutions that have cone data (exact or by interpolation in D), and the report gives the count.
Slip 19:00 UTC: I started a third queue by mistake for 2 min (3 processes); I ended it (its single run had run 2 min, no row written). Back to 2 processes. The three added cases now start when the queue of solution 2 ends.

Score and correction at 19:19 UTC: the 8 replays of the queue (--mb=8) are INVALID. horizon_wave.py's docstring says Mb = M for the note's rows: with Mb = 8 the replay cannot hold g's harmonics, and A + B differs from the full run by a factor 19 up to 2.7e9 (the stored valid rows have |A + mr - run|/|run| of 1e-10; the one Mb = M/3 row, solution 1 D 20.04, 4e-5). The run's own total p1 matched the table in all 8, so the total was right and the split was wrong. Forecast of 10 to 25 min a case: observed 505 to 1750 s, but wasted. I stopped both queues (my processes only). Rows moved to runs/mb8_invalid and not used. Lesson: the validity test is |A + mr - run|/|run| < 1e-6, now a check in horizon_rule.py `table` (a row failing it is dropped).
New queue, Mb = M: cases 1:25.07972:32, 3:22.1407:48, 3:24.4812:48 (the dip flank), 4:30.5369:48, 5:33.5:48, 4:24.3571:48. Time one case first: forecast 15 to 70 min each (a stored Mb 48 case took up to 4300 s), two at a time. If the first takes over 60 min I run only 4 cases in all. Cap is 00:13 UTC.

Amendment at 19:33 UTC (before any fit of the new rows): the first two Mb = M replays took 5 min (M 32) and 13 min (M 48), faster than the 15 to 70 forecast. The cone data of solutions 6 to 11 at D 19 to 40 are at M 48 but their data/cauchy_horizon.csv rows are at M 56 to 128 with 320 to 835 bits, so queue.py's exact-M lookup missed them; `replay` now takes the row of that (solution, D) with the fewest bits. Queue after the present two end (about 20:05): 6:31:48, 6:34:48 and 6:28:48 and 7:31:48 (the bits of the rows used: 532, 529, 320, 562). Forecast for these: 25 to 60 min each (bits 2 to 4 times larger); I time 6:28:48 (320 bits) first. They are test cases (D >= 20). The p1 of each must match data/cauchy_horizon.csv to 1e-3 and A + mr to the run to 1e-3, or the row is dropped.

Score at 20:20 UTC (29 Dec):
- Mb = M timing (forecast 15 to 70 min each): observed 5 min at M 32 and 13 min at M 48 for the first two; the six-case queue took 20:00 to 20:15 for the last of queue B's three. Forecast too slow by a factor 3 to 5.
- Solution 1 dip near D 30 (p1 below both neighbors by 20% or more): not seen. Solved p1 of solution 1 over D 15 to 80 has depth 0.99 (no dip); A itself dips at D 25.08 (ln|A| -11.37 against -10.11 and -10.89), which p1 does not follow because |B| stays. Forecast wrong.
- Dip of solutions 2 to 5 within 3 of observed: R fails (misses 10, 4.7, 2.5, 0 for solutions 2 to 5); R2 passes (misses 0, 0, 2, 0), but R2 was fitted after seeing R's test, so that pass is not a blind one.
- Bars 1 to 3 as written: R fails 1, 2 (median and share) and 3. No bar was loosened.
- Bar 5: each mutation of `check` exits 1 (check_mutations.log).

Note at 20:22 UTC: with the row of solution 5 at D 33.5 the fit cases became 12, and the planted check of R2 failed once (f_lo error 1.7 degrees against 5% = 1 degree, with 2 degrees of planted noise on each f). The 5% limit on an angle was inconsistent with that noise. Changed before any other use: angles within 3.5 degrees (3 standard errors of a median of 5 values at 2 degrees of noise), constants within 5%. The plant mutation now moves q3 by 6% before the error is read. All six mutations exit 1.

Amendment at 20:41 UTC (before any fit with the new rows): 7:31:48 stopped (exit 1, the equation left out misses by 1e-3 at s 1.476); no row. 6:34:48 gave a row. One slot is free (6:28:48 then 6:31:48 still run in the other). Queue in the free slot: 7:34:48, 8:34:48, 10:38:48 (cone data exist at M 48; these are dip-D cases of three more solutions). Forecast 10 to 25 min each (M 48 took 13 min for solution 4), any may stop like 7:31:48; the three done by 21:50 UTC. They are test cases (solutions other than 1, 3, 5).

Amendment at 21:18 UTC: 7:34:48 and 8:34:48 stopped (exit 1, the equation left out misses by 2e-3 and 1e-3) with the fewest-bits row's options (559 and 589 bits). Retry both with the most-bits row (640 bits, J 115, Jc 300; --hi) after 10:38:48 ends in the same slot: one change. Forecast 15 to 40 min each; they may stop again.

Score at 21:35 UTC: 7:34:48 (also with --hi), 8:34:48 and 10:38:48 stopped with the same "equation left out misses by 1e-3 to 2e-3" at M 48; only 6:34:48 of the six solution 6 to 10 cases at M 48 gave a row so far. Forecast (10 to 25 min each, rows) wrong for four of five. 6:28:48 has run 70 min against 25 to 60 forecast. Adding 6:38:48 in the free slot after 7b ends (forecast 15 min, the same solution as the working 6:34:48).

Score at 21:51 UTC: 6:28:48 took about 90 min and 6:31:48 finished by 21:50 (both rows); forecast 25 to 60 min each: slow for the first, fast for the second. Free slot: 6:24:48 and 6:22:48 (cone data at M 48), forecast 10 to 40 min each, both done by 22:40 UTC. Test cases. This is the last queue: nothing is started after 22:45 UTC so that the rows land before the final tables at 23:15.

Amendment at 21:52 UTC: the A + B check of the rows of 6:28:48, 6:31:48 and 6:34:48 (bits 320, 532, 529) gives 8.8e-4, 1.38e-3 and 1.40e-3, so 6:31 and 6:34 are dropped by the 1e-3 limit (written before the rows); the rows with 640 bits give 3e-5 (5:33.5). The limit is not changed. Killed my queue 6:24:48 6:22:48 after 4 min (it used the fewest-bits row) and run with --hi (640 bits, J 115, Jc 300) instead: slot 2: 6:31:48 then 6:34:48; slot 1 after 6:38:48 ends: 6:24:48. Forecast 20 to 45 min each; nothing is started after 22:45 UTC.
Started 6:22:48 --hi at 22:20 UTC in the slot of 6:24:48 (done, row). Forecast 20 min.
Amendment at 22:31 UTC: 6:31, 6:34, 6:24, 6:22 with --hi gave rows (19, ~10 to 20 min each; forecast 20 to 45: fast). Two slots free: 9:34:48 --hi and 11:34:48 --hi, one each, forecast 15 to 30 min or a stop with the equation error as for solutions 7, 8, 10; rows are test cases; the tables are rebuilt at 23:00 UTC whatever has landed.
Score at 22:40 UTC: 9:34:48 and 11:34:48 (--hi) stopped (equation left out, 1e-3), as 7, 8, 10. Rows of solution 6 at 640 bits (6:31, 6:34) give the same A + B misfit (1.38e-3, 1.40e-3) as the 532 and 529 bit rows: bits do not cure it, so those two and 6:38 stay dropped by the 1e-3 limit. No more runs.
Final score at 22:42 UTC: bars after the last row (12 fit cases, 9 test cases of 18 values, 90 p1 rows). R: ab_share 0.667, p1_median 0.813, p1_share 0.267, dips 10: all fail. R2 (non-blind): ab_share 0.833 pass, p1_median 0.430 fail, p1_share 0.967 pass, dips 2 pass. No bar loosened. Mutations of check: swap, phase, plant, dropB, stale, extrap all exit 1; plot --check exits 1 on a mutated SVG.
