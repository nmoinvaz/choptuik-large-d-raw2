# Forecast, written 2026-12-30 07:52 UTC, before the series runs

Runs: large_d_series.run of solution 1 with field coefficients saved (npz), two truncations.
- R1: M 17, J 80, a 0.10, 90 orders, 800 bits. Expect 8-15 min, 1 process, under 1 GB.
- R2: M 25, J 120, a 0.12, 90 orders, 800 bits. Expect 35-45 min (s1A took 2687 s for 110 orders), under 2 GB.
Result: w_j equal s1A/s1B's JSON to all printed digits at the orders both have (same code, same inputs).

## Scores of the first two forecasts (read 2026-12-30 08:48 UTC)

- R1 took 714 s with 90 orders (forecast 8-15 min: hit). R2 took 1392 s (forecast 35-45 min: miss, 40% faster; s1A used 2687 s for 110 orders).
- R2's w_j equal s1A's in every printed digit at all 91 orders (rel. difference 0.0: hit). R1 was compared with s1B, which has another truncation (M 21, J 100), so the "equal" forecast did not apply to it.

# Forecast for step 2 (the special values), written 2026-12-30 08:50 UTC

Written after one pole scan (k = 12 at M 13, J 60: no pole above 1e-12) and a planted-term test that the solver absorbs, so it is not blind.
Expectation: no pole of ConvV's omega at any e_k = -1/(2k+1). Reason: at e_k the u^k row reads 0 E_k = h_k, which fixes one relation among the other unknowns while E_k becomes the free unknown the later rows determine; the system stays square and regular.
The strengths r_k then come out at the noise of the fits, not at a trend in k, in every truncation (bound 1e-9 or better per scan). The series in e converges for |e| < 0.0547 and its coefficients keep the smooth w_j / (n_s^j j^-3/2) run; an asymptotic onset below order 110 is not expected.
Runs: pole scans at k = 10, 12, 15, 20, 30 for (13, 60); k = 10, 12, 15 for (17, 80), each 14 fixed-e solves (about 100 s at (13, 60), 5 min at (17, 80)).
