# Forecasts (times UTC; each written before its run)

## 03:08, periods of solution 6 (forecast.py, forecast.out)

    c at D [10.0, 8.0, 7.5] = [0.86959, 0.84997, 0.84414] fit a 0.72822 b 0.06798
    D 7: T5 8.278286 T6/T5 1.16611 forecast T6 9.6534
    D 6: T5 10.466094 T6/T5 1.18195 forecast T6 12.3704
    D 5: T5 13.819781 T6/T5 1.19051 forecast T6 16.4525
    D 4.5: T5 15.994277 T6/T5 1.19042 forecast T6 19.0399
    D 4: T5 18.688166 T6/T5 1.18990 forecast T6 22.2370

The first run of forecast.py stopped: D 7.5 has no stored row for solution 6. It was rerun with the task's value there.

## 03:08, walk D 7.3 to 4 on the first grid, 6 threads

- Time: 34 points at 1 to 2 minutes each, 35 to 70 minutes. Peak memory under 2 GB.
- Result: D 4 near the ratio forecast above (22.4).

## 03:20, acceptance at D 7

- Time: 5 to 10 minutes on 3 threads.
- Result: second grid within 5e-8 of the first; both moved starts and cfl 2.5 within 1e-9.

## 03:30, score: acceptance at D 7

- The second grid ended at its floor of steps (1e-14) and not at 1e-15, after 6 minutes. Its goal is now 1e-13.

## 03:47, score: walk; and a new forecast

- The walk reached D 5.85 in 36 minutes. D 5.8 stalled and then solved with damped steps. Newton now has 30 steps and the goal 1e-13 (its floor is 1e-15 near D 6).
- Time left for D 5.8 to 4: 18 points or more at 2 to 4 minutes, 40 to 90 minutes.

## 04:20, walk restarted

- Four nodes: 2 of 5 steps of 0.1 ran away below D 5.6; 28 pieces and a smaller largest step did not help. Five nodes, steps of 0.05 growing after two successes.
- Time: 28 points from D 5.4 to 4 at 2.5 minutes, about 70 minutes.

## 04:39

- Steps of 0.1 run away below D 5.3. Largest step 0.05 from here.

## 04:48, acceptance at D 5

- 3 threads beside the walk: about 8 minutes, as at D 6. The grids differ more: forecast |G1 - G2| about 3e-7 (4.5e-10 at D 7, 3.7e-8 at D 6).

## 05:21

- D 5: |G1 - G2| 1.6e-6, forecast 3e-7: missed by 5 times. Period 16.4794094695, forecast 16.4525 (-0.16 %). At D 4 expect |G1 - G2| about 1e-4.
- cfl 2.5 at D 5 again from the first grid: about 13 minutes on 3 threads.

## 05:30, third grid at D 5

- 4 threads beside the walk on 5: about 10 minutes. Forecast |G2 - G3| 5e-9 (|G1 - G2| is 1.6e-6).

## 05:36

- Third grid at D 5: |G2 - G3| 2.1e-10, forecast 5e-9 (better by 24 times). Peak memory 0.25 GB a process.
- Acceptance at D 4.5 (G2, G3, moved starts on G2, cfl 2.5) on 4 threads: about 35 minutes. Forecast |G2 - G3| 5e-9.

## 05:51, identity at D 4 (written before solution 6 is solved there)

- Solutions 1 to 5 at D 4 (ident/probe.py): size 2.187 4.103 5.889 7.690 9.465; half turns J on the cone 0.63 1.95 3.30 4.70 6.10.
- Forecast for solution 6: size 11.24, J 7.50, period 22.24; solution 7 would have size 13.0, J 8.9.
- F changes sign twice per period in solutions 1 to 5 alike, so the count of reversals cannot tell them apart.

## 06:23, acceptance at D 4

- 9 threads after the walk: about 30 minutes. Period 22.39 on the first grid (from D 4.05 at 22.0190). |G2 - G3| 1e-9.

## 07:02, moved starts at D 5 on the second grid

- About 15 minutes. Both return to 16.4794094695 within 1e-11.

Score 07:06: D 4 period 22.3917254830, |G2 - G3| 1.8e-12 (forecast 1e-9). Size 11.236 (11.24), J 7.501 (7.50), period forecast of 22.24 is 0.7 % low; the task's 22.4 is 0.04 % high.
