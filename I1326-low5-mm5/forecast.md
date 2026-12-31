## Solution 5 at D 5, from solutions 1 to 4 (written 2026-12-30 16:08 UTC, before any solve; fc/fc.py, output fc/fc.txt)
- Rule A (the step from solution 3 to 4 at D 5 again): Delta(5) = 13.798.
- Rule B (that step times the ratio of the last two steps at D 6.25, 1.0101): Delta(5) = 13.824.
- Rule A at D 6.25 is 0.017 low, so B is the one I expect to be nearer; my range is 13.80 to 13.84.

## Round trip (written 2026-12-30 16:08 UTC, before the first conversion)
- Conversion of D 7, 6.6, 6.25 on 128 points: under 2 min each, under 3 GB.
- Solves on 128 points, 3 threads: 10 to 20 min each, about 4.2 GB (solution 4 at D 4.9 took 10 min and 4.2 GB).
- D 7 and 6.25 come back within 1e-6 of the stored period; 6.6 within 3e-6.

## D 6.4205 and 6.7947 on 96 points (written 2026-12-30 17:20 UTC, just after their start)
- Both solve with the f64 factors, as D 7 and 6.6 did, in 15 to 35 min each, about 2.8 GB each.
- Delta within 1e-8 of the start (the log-grid value) at both.

## D 6.7947 with --curve=1e-14 (written 2026-12-30 17:30 UTC)
- The stages 1e-12 and 1e-19 pass by the second Jacobian, the stage 1e-26 converges by the fifth; under 15 min on 2 threads.
- Delta within 1e-8 of the start, error by the rows below 3e-9.

## D 6.4205 and 6.7947 with --tol=1e-4 (written 2026-12-30 17:53 UTC)
- Both end SOLVED at Jacobian 2 (the first exact one), in 8 to 15 min each.
- Delta within 3e-9 of the start, constraint below 1e-8.

## Interpolated walk points D 6.5, 6.9, 6.35 and the solve at D 6.25 (written 2026-12-30 18:04 UTC)
- 6.5 and 6.9 solve at Jacobian 2 or 3, 5 to 12 min each; 6.35 too (short extrapolation from 6.4205 side).
- 6.25 from its log-grid state solves in under 20 min, Delta within 1e-6 of 9.818630875883 (stored).

## 64 points at D 7, default nodes and tolerances (written 2026-12-30 18:22 UTC)
- Solves in under 8 min; Delta within 1e-6 of the 96-point value, top quarter of the harmonics above 1e-7.

## Walk with step goals of 1e-6 (written 2026-12-30 18:42 UTC)
- D 6.5 solves in under 20 min, Delta's rows error below 3e-7; then 6.9, 6.35, 6.15, 6 at 10 to 25 min each.

## Threads over the budget of 5 (noted 19:34 UTC)
- About 18:03 to 18:12 and 18:44 to 19:33 UTC: 8 threads (two walks of 3 and a 64-point or 6.25 solve of 2). The older walk had not been ended. Ended with its solve; before any new run, list the running solves.

## Walk to D 6 with a last noise level of 1e-22 (written 2026-12-30 19:41 UTC)
- D 6 from six states (7 to 6.25) solves or is refused within 30 min; solving, its rows error is below 3e-7 and it agrees with 64 points to 1e-6.

## 2026-12-30 20:23 128 points at D 6.25 (second number of harmonics)
Start the 96-point state, goals 1e-4, noise to 1e-22. Forecast: under 25 min, peak under 6 GB, Delta within 1e-7 of 9.818630875217, rows below 3e-7.

## 2026-12-30 20:44 walk at 128 points, D 6
The 96-point solve at D 6 was refused (top quarter of the harmonics 1.4e-6). Start: order 6 in 1/D from the 96-point states regridded.
Forecast: solved within 45 min with 3 threads, Delta 10.46623 +- 1e-5, rows below 3e-7, top below 1e-7.

## 2026-12-30 20:46 128 points at D 6.25 again, last noise 1e-26
With 1e-22 the error by the rows was 9.9e-7, the prior's width: Delta not determined. Start the 128-point state.
Forecast: 20 to 30 min on 2 threads, error by the rows below 1e-8, Delta within 1e-8 of 9.818630875217.
Walk at D 6 restarted with 1e-26 (same forecast, 60 min).
Threads over the budget again: about 25 s at 20:47 UTC, 8 threads, because a kill by name matched more processes than its limit and ended none.

## 128 points at D 6.25 with a last noise of 1e-30 (2026-12-30 21:08 UTC)
At 1e-26 the equations without the constraint leave Delta to 3.2e-7, over the 3e-7 bar. Forecast: under 40 minutes on 2 threads,
that error under 1e-7, Delta within 1e-8 of 9.818630875719.
Score (21:28 UTC): failed. A restart at 1e-26 then 1e-30 left the solution (f64 factors), and 1e-30 alone ended 6.5e-7 away, over the 3e-7 bar. 1e-26 stays the last level.

## Second setting at 96 points, D 7 to 6.25 (nodes kind, 2 threads)
Forecast: 2 hours for the six, each within 1e-7 of the walk's Delta, rows under 3e-7.

## D 6 on 128 points again, from the state the refused solve ended at (2026-12-30 22:01 UTC)
The refused solve reused exact factors after a step of 3.8e-5. Forecast: new factors there converge it, 40 to 60 minutes on 3 threads,
Delta within 1e-6 of 10.466230, rows under 3e-7.
Score (22:22 UTC): met. Six of six, the largest difference 5.1e-8 (D 6.5), the longest 544 s.

## Three more points at 96, D 6.9, 6.7, 6.35 (2026-12-30 22:22 UTC)
The leave-one-out rule needs nine points. Forecast: under 1 hour for the three on 2 threads, each within 1e-6 of a polynomial in
1/D through the six solved ones, rows under 3e-7.
Score (22:32 UTC): failed. Refused at the 1e-26 level: first step 1.2e-3, then 59.

## D 6.125 and then D 6 on 96 points (2026-12-30 22:32 UTC)
The top quarter of harmonics is 2e-9 to 2e-8 at D 6.25 and 6.5 and 1.4e-6 in the refused D 6 state, so that state is taken to be a
bad start and not truncation. Forecast: D 6.125 solves in under 1 hour on 3 threads with a top quarter under 1e-7.

## D 6.125 on 96 points with exact factors and a noise ladder (2026-12-30 23:21 UTC)
1e-19 to 1e-26 in six steps, from the unconverged walk state. Forecast: solves in under 50 minutes on 3 threads, Delta 10.132992 within
2e-6, rows under 3e-7, top quarter under 1e-7.
Threads over the budget once more: 23:21 UTC, about 10 s, 6 threads, r15 was still running when r16 started.

## D 7.5 from its log-grid state on 96 points (2026-12-30 23:22 UTC)
Forecast: under 30 minutes on 2 threads, Delta within 1e-6 of the stored 7.508786832074, rows under 3e-7.

## D 6.35 and D 6.7 on 96 points from predictions by the clean states, exact factors, noise 1e-19,1e-22,1e-24 (2026-12-30 23:41 UTC)
Forecast: under 40 minutes for both on 2 threads. D 6.35 solves with rows under 3e-7; D 6.7 too, though the last try failed.

## D 6.35 and D 6.7 predicted from the converted log states (2026-12-30 23:51 UTC)
Score of the run from solved states: D 6.35 diverged in 6 minutes; D 6.7 stopped. Forecast now: the predicted D 6.35
starts with a first weak step under 1e-3 and solves; both done in under 40 minutes on 2 threads.

## D 6.35 and D 6.7 again, noise from 1e-12 (2026-12-30 23:57 UTC)
Score: the run from noise 1e-19 had a first step of 4.9e-4 as forecast, then diverged, so the forecast failed.
Forecast: both solve with rows under 3e-7, in under 60 minutes on 2 threads.

## Thread budget breach (2026-12-30 23:57 UTC)
About 20 s at 7 threads near 23:57: a kill of the D 6.7 solve failed (it was given two process ids), and the next
chain started beside it. Ended by its own id.

## D 6.35 and D 6.7 again, noise from 1e-12 and --curve=1e-8 (2026-12-31 00:03 UTC)
Score: with --curve=1e-14 D 6.35 got to 1e-15 on one Jacobian and diverged at 1e-19 (failed). D 6.7 stopped.
Forecast: with new Jacobians between stages both solve with rows under 3e-7, under 90 minutes on 2 threads.

## D 6.125 predicted from the log states, noise from 1e-12, --curve=1e-8 (2026-12-31 00:04 UTC)
Score of the exact-factor ladder from the walk state: not finished after 45 minutes, stopped (failed).
Forecast: the first weak step is under 0.01 and it solves with rows under 3e-7 in under 60 minutes on 3 threads.

## D 6.35, 6.125, 6.7 in two phases (2026-12-31 00:34 UTC)
Score: with --curve=1e-8 to the end, the weak steps at 1e-19 did not reach the goal of 1e-9 (failed, stopped).
Phase 1 ends at noise 1e-19 with tolerance 1e-6 (--curve=1e-8), phase 2 goes on to 1e-22 and 1e-24 (--curve=1e-14).
Forecast: each point passes with rows under 3e-7, under 35 minutes a point.

## D 6 from 6.125, 6.25, 6.35, 6.5, 6.6, 6.7; second settings of D 6.35, 6.7, 6.125 (2026-12-31 01:13 UTC)
Score of the two-phase runs: D 6.35, 6.125, 6.7 all passed, rows 2e-8 or less, in under 35 minutes each: held.
Forecast: D 6 passes, under 45 minutes on 3 threads; its echo is 10.4663 to within 2e-4. Each second setting is within
1e-7 of its first, under 15 minutes each on 2 threads.

## D 6.9 again from 6.5 to 7.5 (2026-12-31 01:52 UTC)
Forecast: passes with rows under 3e-7 and top under 1e-8, its echo within 1e-7 of 8.453778214, under 35 minutes.

## D 6, second setting from the phase-1 state (2026-12-31 02:10 UTC)
Forecast: ends SOLVED with rows under 3e-7 and an echo within 5e-7 of 10.4659674, under 40 minutes on 2 threads.

## D 6 from the phase-1 state with harmonics above 80 zeroed (2026-12-31 02:22 UTC)
The D 6 main solve from six extrapolated states did not converge (failed forecast: 45 min). Its top quarter is 2.6e-7
against 4e-9 at D 6.125. Forecast: after zeroing, phase 1 ends SOLVED with top under 2e-8, echo within 5e-7 of
10.4659679, under 35 minutes on 3 threads. If the top comes back above 1e-7 it is truncation at 96, not junk.

## Stopping at a weak step of 3e-5; D 6, then D 5.75 (2026-12-31 02:48 UTC)
Score of the zeroed D 6 start: top came back to 2.3e-7, so by the stated rule it is truncation at 96, not junk. Its
echo 10.4659678976 is within 5e-7 of 10.4659679 (held); 45 minutes, not under 35 (failed).
Forecast: D 6 at 1e-24 passes within 15 minutes (rows under 3e-7, last step moving the echo under 3e-7), echo
10.465968 +- 5e-7. D 5.75 from four states passes within 40 minutes more, echo 11.20 +- 0.02. D 7.5's second setting
passes within 15 minutes, within 1e-7 of 7.508786834095.

## D 6 on 128 points (2026-12-31 02:55 UTC)
Scores: D 6 at 1e-24 on 96 points from the zeroed start diverged (failed). D 5.75 from four states diverged at the
first Jacobian (failed). D 7.5's second setting passed, +6.2e-10 (held).
Forecast: D 6 on 128 points ends SOLVED at 1e-19 within 45 minutes on 3 threads, top under 1e-8, echo within 1e-6 of
10.4659679, peak memory under 5.5 GB.

## The walk on 128 points from D 6 to 5 (2026-12-31 03:08 UTC)
Score of D 6 on 128 points: SOLVED at 1e-19 in 13 minutes, top 1.5e-9, echo 10.465967873, peak 3.9 GB (all held).
Forecast: each step of 0.125 ends SOLVED at 1e-19 within 25 minutes with a top under 1e-7, to D 5.5 at least; D 5 reached
by 07:00 UTC with chance one in two. D 6 passes at 1e-24 within 25 minutes, echo 10.4659679 +- 3e-7.

## The walk by residual-chosen steps (written 2026-12-31 03:18 UTC)
Scored: "each step of 0.125 SOLVED at 1e-19" failed at its first step (D 5.875: start residual 1e-4, diverged; walk/void/a_5.875_step0125.log).
Forecast: steps of 0.0625 from D 6 solve, each in 15 min or less; D 5.75 is reached by 04:30 and D 5.5 by 05:45.
D 5 by 07:00: chance one in four.

## A kick test of D 6.35 (written 2026-12-31 03:36 UTC)
The solved echoes miss a smooth curve by about 1e-6. Forecast: D 6.35, moved by 1e-4 along its weakest directions and solved
at noise 1e-24, comes back within 1e-8 of 9.580229716886 (chance one in three), else it keeps part of the shift or diverges.

## D 6 on 128 points from the predicted state (written 2026-12-31 03:39 UTC)
The walk is stopped: its states keep their predicted Delta, and D 5 is out of reach before the cap. Scored: "D 5.75 by 04:30" not met.
Forecast: D 6, predicted from six states solved at 1e-24 and solved at 1e-17, 1e-22, 1e-24, ends SOLVED by 04:45
(chance one in three); if it does, its echo is within 5e-6 of 10.465968.

## D 6.9 and 6.5 solved again (written 2026-12-31 03:49 UTC)
The kick test at D 6.35 came back: moved by 1.0e-6 in the echo, it returned to within 1.1e-8 (forecast for the 1e-4 kick:
failed, it diverged). Fits of the other nine echoes put D 6.9 at 8.453775978 and D 6.5 at 9.2433171, 2.2e-6 and 9e-7
below the accepted values.
Forecast: solved again at 96 points, D 6.9 lands within 2e-7 of 8.453775978 by 04:20 (chance two in three), and D 6.5
within 2e-7 of 9.2433171 by 04:40 (one in two).

## D 6.9 and 6.5 from clean starts (written 2026-12-31 04:00 UTC)
The re-solve of the accepted 6.9 state diverged (scored: forecast failed). Its accepted record has a top quarter of
harmonics of 3.2e-7, a hundred times its neighbours'. Both points are now predicted from the six states converted from
the log grid. Forecast: D 6.9 solves within 2e-7 of 8.453775978 with a top quarter under 3e-9 by 04:20 (two in three).

## D 6 on 128 points and D 6.9, 6.5 on 96, two runs with J in double-double (written 2026-12-31 04:07 UTC)
Scored: the clean 6.9 solve with f64 factors did not solve (forecast failed), and D 6 did not solve by 04:45 either
(forecast failed). Both blew up at noise 1e-22 on f64 factors, whose directions go below sigma 1e-17.
Forecast: run a of D 6 passes noise 1e-19 by 05:30 and D 6 is solved by 07:00 (chance one in two), its echo within 5e-6
of 10.465993. D 6.9 is solved within 2e-7 of 8.453775978 by 05:30 (two in three).

## The same three with a new J sooner (written 2026-12-31 04:13 UTC)
Run a of D 6.9 with --curve=1e-8 broke at noise 1e-17: it reused the J of the start and took a step of 0.25 (scored:
the 05:30 forecast for D 6.9 stands). All three restart with --curve=1e-6. Forecast: D 6.9 run a passes (two in three);
D 6 solved by 07:00, one in two, unchanged.

## D 6.9 and 6.5 with --curve=1e-7 (written 2026-12-31 04:53 UTC)
With --curve=1e-6 the goal at noise 1e-17 is 1e-8 and D 6.9 took a new J of 6 minutes per halving of the step: stopped
there, at 8.453776028 with the echo not yet determined. D 6.5 now runs first. Forecast: D 6.9 solved by 06:30 within 2e-7 of 8.453775978
(two in three); D 6.5 solved by 05:45 within 2e-7 of 9.2433171 (one in two).

## D 6 again with --curve=1e-7 (written 2026-12-31 05:03 UTC)
Run a with --curve=1e-6 asked for steps of 1e-8 at noise 1e-17 and floored at 1e-8 to 6e-8 over two new J's: stopped at
10.465992044 (echo not determined at that noise). D 6.5 with 1e-7 went through run a on one J, to 9.243317229457 +- 2.5e-10,
against 9.243318020 accepted and 9.2433171 from the fits.
Forecast: D 6 run a done by 05:30, D 6 solved by 06:10 (two in three), within 5e-6 of 10.465993.

## Control: D 6.25 scaled by 1.05 (written 2026-12-31 06:27 UTC)
rt_control.py scaled on the 96-point state, f64 factors. Forecast: done by 06:45; not counted (no SOLVED, or another echo) with two
in three.

## Control: the same state unscaled (written 2026-12-31 06:29 UTC)
The scaled start exits 2 without SOLVED. To see the check pass, the same command with --scale=1.0 and one stage at 1e-24.
Forecast: done by 06:45; counted (two in three).

## D 6 second setting (written 2026-12-31 06:33 UTC)
Other nodes, orders and weight on 128 points, from run a's state, 2 threads. Forecast: done by 07:30, within 1e-7 of the first
(two in three).

## D 6 ending at 10^-22 (written 2026-12-31 06:38 UTC)
Run b diverged at 10^-24, on a new J at sigma 10^-21. At noise 10^-22, before that, it had converged with an error by the rows of
1.8x10^-9 at 10.465991947117. Run c repeats it and stops there. Forecast: SOLVED by 07:20, within 2x10^-7 of 10.465991947 (nine in ten).

## D 6 with --pass=5e-6 (written 2026-12-31 06:50 UTC)
Run c stopped after one step at 10^-22, with an error by the rows of 9.7x10^-7: a pass of 3x10^-5 takes the first step there.
Run d is run b's path with a pass of 5x10^-6. Forecast: done by 07:27, SOLVED within 2x10^-7 of 10.465991947 with an error by
the rows below 10^-8 (nine in ten).

## Control with a ladder ending at 10^-19 (written 2026-12-31 07:09 UTC)
Unscaled, unscaled with --mutate=ref, and scaled by 1.05, same ladder, 2 threads. Forecast: done by 07:30; exits 0, 1 and 1 (two in
three).

## D 6 second setting from the point's state (written 2026-12-31 07:24 UTC)
Scores: run d SOLVED at 07:22 with 10.465991947073 and an error by the rows of 1.8x10^-9 (held). The control unscaled with a
ladder ending at 10^-19 exits 0 (held). D 6's second setting ended NOT SOLVED at 10^-24 (failed).
Forecast: one stage at 10^-22 from the point's state, 3 threads, SOLVED by 07:50 within 5x10^-7 of the point (two in three).

## D 6 second setting again, from its own converged state (written 2026-12-31 07:44 UTC)
Score: the second setting from the point's state was SOLVED at 07:43, 2.2x10^-9 from the point (held), with an error by the
rows of 8.9x10^-7.
Forecast: 5 threads, SOLVED by 07:58 within 10^-8 of the point, error by the rows under 3x10^-7 (one in two).

## Score of the second setting again (2026-12-31 07:50 UTC)
SOLVED 07:49, 2.2x10^-9 from the point (forecast within 10^-8: held), error by the rows of the second setting 2.8x10^-9 (held).
