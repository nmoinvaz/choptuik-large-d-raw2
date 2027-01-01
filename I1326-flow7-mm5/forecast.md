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
