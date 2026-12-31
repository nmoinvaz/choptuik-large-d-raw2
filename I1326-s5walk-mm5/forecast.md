# Forecasts of the walk of solution 5 from D 6

## 2026-12-31 16:22 UTC: periods, before any solve of this walk

Two rules, both starting from the solved D 6 point and solutions 2, 3 and 4 (`probe/forecast.py`).
Rule 1 carries P5/P4 at D 6 down as P4/P3 changes with D. Rule 2 carries (P5−P4)/(P4−P3) at D 6 down as
(P4−P3)/(P3−P2) changes with D. Neither is fitted to anything below D 6 for solution 5.

| D | rule 1 | rule 2 |
|---|---|---|
| 5.875 | 10.831 | 10.818 |
| 5.75 | 11.217 | 11.190 |
| 5.5 | 12.049 | 11.988 |
| 5.25 | 12.955 | 12.854 |
| 5.125 | 13.435 | 13.313 |
| 5 | 13.934 | 13.792 |
| 4.75 | 15.002 | 14.827 |
| 4.5 | 16.187 | 15.995 |
| 4.25 | 17.509 | 17.305 |
| 4 | 18.983 | 18.742 |

Rule 2 is the better bet: rule 1 lies above the coordinator's 18.81 ± 0.03 at D 4, and rule 2 is 0.07 below it.

## Time per point

One point is two solves on 128 harmonics (noise to 1e-19, then to 1e-22). At D 6 on 3 threads they took 51 and
33 minutes. On 6 threads, with J in double-double: 30 to 50 minutes a point. With rounded f64 factors and one
exact stage: 15 to 30 minutes. Below D 5 the smallest singular values rise and the second solve may not be needed.
192 harmonics will be needed near D 4.25 and cost 3 to 5 times as much.

## 2026-12-31 16:22 UTC: D 5.875

From an order-7 prediction in 1/D (start max|F| 3.3e-5, `probe/p5875.txt`), 6 threads for each setting.
Forecast: the exact setting solves, Delta 10.8180 ± 3e-4; the fast setting has about an even chance, since the same
step diverged before from a start of 8.4e-5. Peak 4 to 5 GB each, 30 to 60 minutes.
