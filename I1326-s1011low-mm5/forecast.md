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
