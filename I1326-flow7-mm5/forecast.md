# Forecasts

## Written 2027-01-01 09:30 UTC, before any run for solution 7

From the task (step rule): the step from solution 6 to 7 is 3.708 at D 4, 3.125 at D 4.5, 2.658 at D 5, each within 1.2 %.
With solution 6 at 22.3917254830072, 19.094945522126, 16.47940946966 (notes/FLOW_PERIOD.md) that is:

| D | period of solution 7 | 1.2 % of the step |
|---|---|---|
| 4 | 26.0997 | 0.0445 |
| 4.5 | 22.2199 | 0.0375 |
| 5 | 19.1374 | 0.0319 |

Solution 7 has 13 growing modes at D 4.

## Solves of solution 6 from a start made from 4 and 5 (test of the start)
Result: converges to the known period at D 4.5 and D 4 within 1e-8. Time: under 10 min each at 4 threads.

## 10:15 UTC: solution 7 at D 9.3 from the flow67 state (folder w93)

Start: the state of I1326-flow67-dh610/r8/g1/sol_9.3_g.txt (mismatch at most 4e-6). Runs: 20 and 32 pieces, 4 threads each.
Forecast: one of the two falls below 1e-10 within 45 minutes and gives the period within 1e-6 of the stored 7.260914408873.
Odds 0.5.

## 2027-01-01 10:22 UTC

Score of 10:15: both runs (x1 0.05, xs 0.2) stalled, so the forecast as written failed. With x1 0.1 xs 0.3 and then 0.2 and 0.4 the solve
converged at 10:19: 7.260914428983 on 26/30/22, 2.0e-8 from the stored value.
Score of 09:33: solution 6 built from 4 and 5 did not converge. Failed.

Walk of solution 7 from D 9.3 to 4 on 20/24/18, 5 threads. Forecast: reaches D 6 within 60 minutes and D 4 within 4 hours.
Odds 0.6. Periods at the three scored D within 1.2 % of 26.0997, 22.2199, 19.1374: odds 0.75 if the walk arrives.

## 2027-01-01 11:28 UTC

Walk: D 7 reached at 11:24, period 11.033542763505 on 20/24/18. Step from solution 6 there 1.37972, the rule's 1.38722.
Forecast for the walk: D 4 by 13:00 UTC. Odds 0.7.
Acceptance at D 7: G2 up and G3 down, 1 thread, moved by 0.001 in the half period. Forecast: both within 1e-7 of the walk's value on G2,
done within 40 minutes.

## 12:14 UTC, scoring and D 6 checks
- Walk forecast of about 10:23: "reaches D 6 within 60 min" failed (D 6 at 12:13).
- D 7 acceptance: done within 40 min, and the two grids agree to 2.0e-9 (held, bar 1e-7); walk G1 is 1.5e-6 from them.
- D 6 moved starts: G2 and G3 agree with each other within 2e-7 and with the walk (14.291830242) within 5e-6. Time about 30 min.
- Walk: D 4 by 14:30 UTC, odds 0.7.

## 12:38 UTC, scoring the D 6 checks
- G2 and G3 agree to 3.1e-9 (held, bar 2e-7). Done in 14 min (330 s and 514 s; held).
- Walk G1 is 2.0e-5 from them (failed, bar 5e-6): the coarse grid's own error at D 6.
- Steps at D 5, 4.5, 4 to be scored as a blind test: 2.658, 3.125, 3.708, each within 1.2 %.
- Walk: D 5 by 13:45 UTC, D 4 by 15:00. Odds 0.7.

## 12:48 UTC, pilot of the mode count: solution 7 at D 6 (G2 state), count=32, 3 threads
Forecast: done within 30 min, with 13 settled real positive rates above the cone's rate (2k - 1 for k = 7), as at D 4.
Odds 0.6.

## 12:51 UTC, mode count at D 6 on G3 (count=32, 3 threads)
Pilot on G2 took 164 s: 14 real positive rates, 13 above the largest. Forecast: G3 has the same 14, each within 1e-6; the complex
pairs do not agree between the grids. Done within 12 min.

## 12:57 UTC, scoring the mode counts at D 6
- G2: 13 above the cone's rate, 164 s (held).
- G3: the same, largest difference 1.1e-8 (held, bar 1e-6), complex pairs not shared (held), 314 s (held).

## 13:34 UTC, walk on grid W (n0 20, nn 28, nf 22), 7 threads
Forecast: the first step (D 5.7525) converges in 6 Newton steps or fewer (odds 0.7); D 5 solved by 15:15 (odds 0.65);
D 4.5 by 16:30 (0.45); D 4 by 18:00 (0.25). Period at D 5 within 1.2 % x 2.658 of 16.47940946966 + 2.658 = 19.137.

## 14:56 UTC, walk on W with tol 1e-9
At 14:56 the walk is at D 5.3499 (17.272824). Forecast: D 5 solved by 16:00 (odds 0.7); D 4.5 by 17:40 (0.35); D 4 by 18:40 (0.1).

## 15:58 UTC, D = 5 acceptance (4 threads) with the walk beside it (4 threads)
Walk state at D 5: 19.136887228824 (reached 15:57; 13:34-entry forecast of 15:15 FAILED, 14:56-entry forecast of 16:00 held).
Forecast: G2 up and G3 down both solve by 16:50 (odds 0.85); each within 1e-5 of the walk (0.8); spread below 1e-7 (0.8);
step from 6 within 1.2 % of 2.65775 (0.95 if they solve). Walk D 4.5 by 18:20 (0.45); D 4.5 accepted by 19:00 (0.25).

## 16:21 UTC, D = 5 G3 again with tol 3e-9
The 15:58 entry: G2 solved (19.136887210047), G3 "both solve" FAILED at tol 1e-10: residual 1e-18, correction floor near 1e-9.
Forecast: G3 down solves by 16:40 (0.85), within 5e-8 of G2 (0.9).

## 16:29 UTC, D = 5 accepted, walk to 4.5 on 8 threads, step 0.027
16:21 entry held: G3 19.136887221606 at 16:28, 1.2e-8 from G2.
Forecast: walk at D 4.5 by 17:50 (0.6); D 4.5 accepted by 18:25 (0.5); D 4 not reached before the cap (0.97).

## 17:41 UTC, scoring the walk; mode count and drift at D 5
16:29 entry: walk at D 4.5 by 17:50 FAILED: it stopped at D 4.69 (17:40), the step below 0.005 after a start at residual
1.6e-6 stalled at 1.9e-7. D 4.5 and D 4 are not reached; D 4 not reached before the cap held.
Forecast: rates on the accepted D 5 states (G2, G3; 4 threads each) done by 18:05 (0.85); 13 real settled rates above the cone's
rate on both (0.75), agreeing within 1e-6 (0.8). Drift at D 5 between 1e21 and 1e23 (0.5).

## 17:51 UTC, scoring the D 5 mode count and drift
17:41 entry: rates done by 18:05 HELD (17:46); 13 above the cone's rate on both grids HELD; agreement within 1e-6 HELD (2.0e-9);
drift between 1e21 and 1e23 HELD (6.7e21).

## 18:02 UTC, cause of the walk's stop at D 4.69, before any run
Read first (not a forecast): the walk stopped after ONE failed solve (D 4.6848). Its step had shrunk from 0.022 to 0.0052 because
every solve with 6 or more iterations multiplies the step by 0.7, and a failure below 0.01 ends the walk.
Forecast: (a) the cause of the damped steps and of the failure is W's grid, not the branch: G2 solves D 4.6848 from the walk's own
failed start (0.7). (b) G2 solves D 4.69 from W's state, and W's period there is within 1e-6 of G2's (0.75), further than 1e-8 (0.7).
(c) The setting that matters: nn (0.35), k (0.3), n0 (0.15), none of them, the branch is that hard on every grid (0.2).
(d) No fold: the branch goes on to D 4.5 (0.9).

## 18:42 UTC, scoring the G2 solves and the line-search probe
18:02 entry: (a) FAILED: G2 stalls from the walk's failed start too. (b) within 1e-6 HELD (W and G2 differ by 4.6e-9 at D 4.69);
"further than 1e-8" FAILED; "G2 solves D 4.69" FAILED by the letter: it sits on the solution and creeps at its noise floor.
Probe (stall/logs/probe_*.log): along the refused steps r(u + l d) - (1 - l) r(u) goes as l^2 down to a floor, so the Jacobian is
exact; the failed start's full step is refused because the next correction is 1.2 times this one (curvature, not noise).
Forecast: drift at D 4.69 within a factor 30 of D 5's 6.7e21 times e (0.7), that is no singular point there; the W solve at
D 4.66 from states 0.03 and more above converges (0.6).

## 20:01 UTC, the walk's failed start with 40 pieces and with full steps
Forecast: 40 pieces solves D 4.6848 from that start (0.65), in at most 5 iterations (0.4). Full steps without the monotonicity
test on 20 pieces converge too (0.4).

## 20:19 UTC, scoring 40 pieces and full steps; main's second engine
20:01 entry: 40 pieces solves FAILED (it refuses every damped step as 20 pieces does); full steps converge HELD (SOLVED, period
20.9973359408, the start was 5e-9 off). So the cause is the damping test, not the grid, the pieces or the branch.
Forecast: main's engine=multi solves from the same start (0.6).

## 20:22 UTC, before the walk with the tenfold-fall rule (drop=10)
The stall check (D 4.6848 from the failed start) solves under drop=10 (0.85); its noise floor may need the at_floor rule (0.4).
The walk then reaches D 4.5 with no failed solve (0.7). G3 at D 4.5 solves from a start moved 0.001 in at most 30 iterations
(0.75). The standing forecasts of the step (3.125 at D 4.5, 3.708 at D 4, each within 1.2 %) are t5's and stand.

## 21:22 UTC, the walk restarted with states 0.01 apart
At D 4.68 the predicted start's residual is 2.3e-5 from states 0.04 apart, 3.9e-6 from 0.015, 4.6e-7 from the newest four.
Forecast: with --gap=0.01 no walk step fails down to D 4.5 (0.6).

## 23:59 UTC, after the walk stopped at D 4.632; before the small-residual rule
The restarted walk reached 4.632 (periods off their starts by 1e-9) and stopped at 4.6292: forecast "no failed step to 4.5"
FAILED. Forecast: with a step also accepted under residual 1e-9, the 4.6292 start solves (0.6). The walk then reaches 4.5
before 01:30 UTC (0.35). D 4 is not reached within the cap (0.9).

## 01:27 UTC, D 4.69 not accepted (G2 solved, G3 not); before D 4.7668
Forecast: D 4.7668 is accepted by G2 and G3 from starts moved 0.001 (0.6), with the step within 1.2 % of the rule (0.95).

## 01:46 UTC, before the G3 reruns with full=1e-5
Forecast: at least one of D 4.69 and D 4.7668 is accepted (0.65); both (0.45).

## 03:18 UTC, score of the G3 reruns
D 4.69 and D 4.7668 not accepted: G2 solved both, G3 solved neither, with or without full steps. "At least one accepted (0.65)" FAILED.

## 03:39 UTC, remaining scores
18:42 entry: drift at D 4.69 is 5.0e20, 13 times below D 5's, so no singular point there (held; the wording "times e" was a slip).
The W solve at D 4.66 from far states (0.6) FAILED.
20:22 entry: the stall check solves under drop=10 (0.85) HELD, through the at_floor rule (0.4); walk to D 4.5 with no failed solve
(0.7) FAILED; G3 at D 4.5 not run.
21:22 entry: no failed step to D 4.5 with --gap=0.01 (0.6) FAILED.
23:59 entry: D 4.6292 solves under the residual rule (0.6) HELD; walk to D 4.5 before 01:30 (0.35) FAILED; D 4 not reached (0.9) HELD.
01:27 entry: D 4.7668 accepted (0.6) FAILED; its step is not scored.
Task forecasts not tested: step 3.125 at D 4.5 and 3.708 at D 4, 13 modes at D 4, last light rings ending at 3.915 after 4.69 turns.
