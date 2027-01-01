# Plan and forecasts

## Plan

| what | choice |
|---|---|
| slices | polar-areal, center to the past light cone of the accumulation point |
| unknowns | U and v on Chebyshev points of y = z^2, packed to the center by y = B q / (1 + B - q) |
| time | 5-stage Radau IIA collocation, double-double states |
| period | multiple shooting over S pieces of the half period, Newton for all pieces and the period |
| start | flow solution files, evolved between their clocks (start values only) |

Memory at M 224, S 32: about 0.5 GB. At M 320, S 96: about 2 GB. Both inside 8 GB.
Time at M 224, S 32, 32 steps per piece, 5 threads: 60 s per Newton step with a new Jacobian.

## Forecasts

Written 2027-01-01 05:42 UTC. Times are this machine, 5 threads.

| run | forecast time | forecast result | score |
|---|---|---|---|
| solution 2, M 288 and M 320, B 0.01 | 45 min | both within 1e-7 of M 224 | |
| solutions 3 and 4, three grids and moved starts | 2.5 h | within 1e-6 of the stored periods | |
| solution 5, first converged grid | 3 h from its start | converges, needs M 320 and S 96 | |
| solution 5, three grids | 2 h more | agree with each other to 1e-5 | |

06:14 UTC. Solution 3, M 224, S 48, B 0.01, up to 15 Newton steps: forecast 25 min, converged (period within 1e-6 of a grid study) with even odds.

06:55 UTC. Scores: the 06:14 forecast (solution 3 at M 224 converged, 25 min) was wrong: M 224 is under-resolved.
06:55 UTC. Solution 3, M 320, S 48, B 0.01, up to 12 Newton steps: forecast 30 min, converged with even odds.
07:17 UTC. Solution 3, M 448, S 48, B 0.01, up to 10 Newton steps: forecast 60 min, converged with odds 2 in 3.
08:06 UTC. Score of the 07:17 forecast: not converged after 5 steps (residual 0.80, steps growing); stopped. Odds were wrong.
08:15 UTC. Solution 3, M 448, S 48, B 0.01, steps 16 with --refine 0:8,1:4,-1:4,-2:2, from the flow start: forecast 45 min, converged with odds 2 in 3.

09:02 UTC. Solution 3, M 448, S 48, B 0.01, steps 16 refined, from the flow start, with --weight field --damp residual
(polar_w). Forecast 35 min (about 5 min per step, 6 steps), converged with odds 3 in 5. Reason: J dx = -r holds to linear
order and a full step would leave 0.12 of 0.85 (r1/scratch/fd_s3.log).
09:20 UTC. Score: not converged; the second Newton step was a 100 % change (s3w_448.log). Stopped. Next: M 256 and M 320 with the refined steps, 10 min each, converged with odds 1 in 2.
09:29 UTC. Solution 3, M 320, B 0.003, S 48, steps 16 refined, weight field, natural damping: 12 min, converged with odds 2 in 5.
09:52 UTC. Score: M 320 B 0.003 with --mu 1e-13 reached residual 2e-4, period 11.3249787 in 13 min, then no descent. Continue with --damp residual --mu 1e-12: 10 min, residual below 1e-8 with odds 1 in 2.
10:06 UTC. Solution 3 via runs.py (r2), M 320 B 0.003 from the flow start with --mu 1e-12 --damp residual --rtol 1e-8: 15 min, period 11.3249787 within 2e-7, converged flag with odds 2 in 3.
10:16 UTC. Score: void, noisy start file (residual 47). Rerun in r3 with the start written on B = 0.01, same forecast.
10:33 UTC. Score of the r3 M 320 run: stopped after 5 steps, residual 6.8e-6, period 11.3249727, steps at lambda 0.125; not converged.
10:33 UTC. r3: solution 2 round (3 threads, 40 min; M 192, 224, 256 give 7.696311, 7.6963086, 7.6963085; moved starts within 1e-8) and
solution 3 moved +0.1 % (2 threads, 40 min; period back within 1e-4 of 11.324973 with odds 1 in 2).
10:59 UTC. Score: r3 solution 2 grids as forecast (7.6963095, 7.69630858, 7.69630852); moved starts of the flow-based start did not converge, forecast wrong. Solution 3 +0.1 % from the flow-based start: residual 22, period 11.32838 after 4 steps, stopped.
10:59 UTC. r4: solution 2 all runs on 2 threads (30 min; grids as in r3, M 288 within 1e-10 of M 256, moved starts within 1e-8 of M 224 with odds 3 in 4). Solution 3 M 320 on 3 threads, two stages (30 min; 11.324979 +- 1e-6, converged with odds 3 in 4).
11:32 UTC. Score: r4 solution 3 M 320 converged at 11.3249790294, as forecast. Its +0.1 % start (3 threads, 35 min): returns to within 1e-6 with odds 1 in 2.
12:06 UTC. s2_M288 from s2_M256, tol 1e-7, 2 threads: forecast 18 min, period within 5e-10 of 7.6963085225. Solution 3 moved run, stage b: forecast converges or stalls near 11.3338, not 11.32498.
12:06 UTC. Score: r4 solution 2 moved starts of the converged state returned within 2.7e-12 (forecast within 1e-8).
12:11 UTC. Score: s2_M288 converged in 4 min (forecast 18), 7.6963085225165386, 2e-11 from M 256, inside the forecast. Controls on solution 1 in r4: 5 min each, coefficient fires, kink does not.
12:28 UTC. Score: r4 solution 3 moved +0.1 % stayed at 11.3337952 (residual 4.9e-6 after 6 stage-b steps, step not shrinking), not 11.32498; stopped. As forecast at 12:06; the 11:32 forecast (returns, odds 1 in 2) was wrong.
