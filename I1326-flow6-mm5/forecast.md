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
