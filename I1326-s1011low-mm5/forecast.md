# Forecast, written 2026-12-26 19:44 UTC before the walks

- Seconds per point, two walks of 2 threads at once: D 41: 120, D 32: 200, D 25: 450.
- Lowest D within the cap: 22 for both solutions.
- a: 0.028 (10) and 0.030 (11) at D 56, raised by 0.0002 per unit of D, to 0.033 and 0.035 at D 32; below that from the
  ustar of the walked states, under 0.95 of its line.
- M 57 to 65 at each point, J 300 at first, rising to about 500 at D 32 and 800 at D 25.

## 2026-12-26 22:06 UTC: J below the lowest D

Time per point at the lowest D: solution 10, D 27: 947 s with one J retry (M 81, J 800); solution 11, D 30: 532 s
(M 81, J 820). Forecast of the J of the value:

| D (10) | J    | D (11) | J   |
|--------|------|--------|-----|
| 26     | 920  | 29     | 880 |
| 25     | 1000 | 28     | 920 |
| 24     | 1100 | 27     | 960 |

M step of 11 at M 81: 7e-9, 6e-8, 2e-7, 6e-7 at D 33, 32, 31, 30. At the top M 89 it may pass 1e-6 near D 25; 10 is at 3e-8
at D 27. The script's --Jmax is 1000 by default; the walks below D 27 (10) and D 30 (11) take 1600.

## 2026-12-26 22:08 UTC: before the runs below D 30 (11) and D 26 (10)

J and M of the value, seconds per point (retries in).

| D (11) | J    | M  | s    | D (10) | J    | M  | s    |
|--------|------|----|------|--------|------|----|------|
| 29     | 880  | 89 | 700  | 25     | 1000 | 81 | 900  |
| 28     | 920  | 89 | 750  | 24     | 1100 | 81 | 950  |
| 27     | 960  | 89 | 800  | 23     | 1220 | 81 | 1050 |
| 26     | 1040 | 89 | 850  | 22     | 1340 | 81 | 1150 |
| 25     | 1120 | 89 | 900  |        |      |    |      |
| 24     | 1240 | 97 | 1900 |        |      |    |      |
| 23     | 1380 | 97 | 1600 |        |      |    |      |
| 22     | 1520 | 97 | 1800 |        |      |    |      |

Solution 10 D 26 is running (M 81, J 800 or 920).

## 2026-12-27 00:40 UTC: solution 10 below D 22 (the second slot)

Scored so far (J of the value, seconds): 10 D 25/24/23/22 = 980/980/1140/1320 and 1155/1069/2313/2674 s (forecast
1000/1100/1220/1340 and 900/950/1050/1150 s); 11 D 29/28/27/26/25 = 1000/1000/1160/1160/1380 and 1242/1070/1708/1552/2684 s
(forecast 880/920/960/1040/1120 and 700/750/800/850/900 s). J was near, time was under by a factor of 1.2 to 3.

| D (10) | J    | M  | s    |
|--------|------|----|------|
| 21     | 1520 | 89 | 3200 |
| 20     | 1520 | 89 | 3000 |

D 20 may not finish: the cap of the task is 03:41 UTC.

Score: 10 D 21 gave J 1520 and 3627 s, D 20 gave J 1760 and 4246 s (forecast 1520/3200 s and 1520/3000 s). Lowest D
reached by 03:41 UTC: 20 for solution 10 and 25 counted for solution 11 (the forecast of 19:43 UTC said 22 for both).
