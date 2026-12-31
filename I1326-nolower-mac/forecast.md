## Round 1, 2026-12-31 09:15 to UTC
- *Line A:* exact linear relations between the numbers of solutions 1 to 7 at infinite D (frequency, its first slopes, the slope of the growth rate, strength, amplitude). Outcome: none; the best fits stop at 1e-6 of the range, the data are good to 1e-9. (anim/links/exact_links.py)
- *Line B:* the second order of the period in 1/(D - 2) seems to vanish for high solutions (coefficient 0.0009 from solutions 1 to 7). Outcome: REFUTED, the period law gives 0.0634 of the square of the first (first 3.47152 k/n, step of omega^2 1.8950569). (period_orders.py, law_orders.py)
- *Line C:* why one growing mode per unit of strength without an echo. FOUND: growth = 2 + r_m (r_j - r_m), one mode for each lower solution m. 22 modes at indexes 2 to 8, worst miss 0.024, nothing fitted.
- Forecast for index 7 (two of its seven modes were not seen on the real axis): 5.4500 and 5.4601, so close that they may be one complex pair. Blind, not computed before: index 9 and 10 from the same formula, written by lower_solutions.py's rule before the runs.

Forecast of the rates, written 09:07 UTC before the runs:
index 7, r 3.74884: 2.0000 2.9422 3.7941 4.5296 5.1082 5.4500 5.4601
index 9, r 4.24139: 2.0000 2.9567 3.8465 4.6552 5.3632 5.9414 6.2492 6.3450 6.4971
index 10, r 4.46812: 2.0000 2.9617 3.8642 4.6965 5.4438 6.0855 6.5913 6.6170 6.9143 6.9745
index 12, r 4.89110: 2.0000 2.9690 3.8899 4.7557 5.5571 6.2821 6.9149 7.3033 7.4329 7.8037 7.8651 7.9764
Outcome of the blind test: index 9 all eight within 0.030; index 10 seven real ones within 0.036; the two unseen modes are complex pairs, index 7 5.456480 +- 0.007087i (forecast 5.4500, 5.4601), index 10 6.611806 +- 0.033424i (forecast 6.5913, 6.6170).
The same idea with echo: fails with a straight-line center; the closed-form center is the limit there.

Forecast 09:09 UTC, before the runs of index 15 and 20 (largest miss expected 0.05 to 0.07; close neighbors may be swinging pairs):
index 15, r 5.465955: 2.0000 2.9760 3.9147 4.8117 5.6617 6.4584 7.1939 7.8578 8.2361 8.4372 8.9142 9.0754 9.2642 9.4199 9.4514
index 20, r 6.310610: 2.0000 2.9828 3.9383 4.8643 5.7582 6.6168 7.4368 8.2138 8.9430 9.6065 9.6183 10.2325 10.7764 10.8538 11.2385 11.5409 11.6037 11.8519 11.8724 11.9550
