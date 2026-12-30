# Forecast, written 2026-12-30 07:52 UTC, before the series runs

Runs: large_d_series.run of solution 1 with field coefficients saved (npz), two truncations.
- R1: M 17, J 80, a 0.10, 90 orders, 800 bits. Expect 8-15 min, 1 process, under 1 GB.
- R2: M 25, J 120, a 0.12, 90 orders, 800 bits. Expect 35-45 min (s1A took 2687 s for 110 orders), under 2 GB.
Result: w_j equal s1A/s1B's JSON to all printed digits at the orders both have (same code, same inputs).

## Scores of the first two forecasts (read 2026-12-30 08:48 UTC)

- R1 took 714 s with 90 orders (forecast 8-15 min: hit). R2 took 1392 s (forecast 35-45 min: miss, 40% faster; s1A used 2687 s for 110 orders).
- R2's w_j equal s1A's in every printed digit at all 91 orders (rel. difference 0.0: hit). R1 was compared with s1B, which has another truncation (M 21, J 100), so the "equal" forecast did not apply to it.

# Forecast for step 2 (the special values), written 2026-12-30 08:50 UTC

Written after one pole scan (k = 12 at M 13, J 60: no pole above 1e-12) and a planted-term test at the solver's h_k. Newton absorbs that plant (it shifts the constraint h_k = 0, not omega), so it is no control; the controls plant the pole in the data given to the fit (scan, series_poles).
Expectation: no pole of ConvV's omega at any e_k = -1/(2k+1). Reason: at e_k the u^k row reads 0 E_k = h_k, which fixes one relation among the other unknowns while E_k becomes the free unknown the later rows determine; the system stays square and regular.
The strengths r_k then come out at the noise of the fits, not at a trend in k, in every truncation (bound 1e-9 or better per scan). The series in e converges for |e| < 0.0547 and its coefficients keep the smooth w_j / (n_s^j j^-3/2) run; an asymptotic onset below order 110 is not expected.
Runs planned: pole scans at k = 10, 12, 15, 20, 30 for (13, 60); k = 10, 12, 15 for (17, 80), each 14 fixed-e solves (about 100 s at (13, 60), 5 min at (17, 80)).
Runs made: (13, 30), (13, 40), (17, 30), (21, 30), k = 10-30, because the (13, 60) and (17, 80) walks stalled near e_J and e_9 (conditioning of the top powers). Omega there is truncation independent to 1e-13, so the smaller sets answer the question.

## Scores of the step 2 forecast (read 2026-12-30 09:41 UTC)

- No pole at any e_k: hit. Medians of r_k by k are 1e-12 (k 10) to 6e-19 (k 30), all inside the fit ranges; the series fits give |r_10| below 2e-15 in the three settings.
- The series converges for |e| < 0.0547 with no asymptotic onset below order 70: hit for orders up to 72. Orders above about 75 of the M 25, J 120 run differ from the other truncations (9e-7 at order 80, 0.84 at 110), so no statement is made about them. Not forecast.
- Planned truncations (13, 60) and (17, 80) not used for the scans: miss.

# Forecast for step 3 (the second branch), written 2026-12-30 09:42 UTC

Written after the (13, 30) trace had reached omega 27.06 on branch 2 and after the J table; those two runs were made before this forecast, so they are not scored. It covers what is left.
- The R1 and R2 step-1 tables (first branch at 12 and 4 values of e): omega from Newton equals the Pade fractions to 1e-9 and the series sum to 1e-8 where the sum has converged. R2 (3 GB peak) done by 10:30.
- Branch 2 has no end in the resolved range: its omega rises past 27 at e = -0.0456. Whether it goes to infinity, turns or meets another solution is not forecast to be decided: at J 40 and 60 omega moves by 3e-2 at omega 26, and no truncation I can run (J up to 60, e at the limit of the top-power conditioning) will settle it.
- No meeting with solutions 2-4 in the resolved range (their omega there is 7-11, branch 2's is above 11.2 and rising).

## Scores of the step 3 forecast and the step 1 tables (read 2026-12-30 13:50 UTC)

- Step 1: omega from Newton equals the fractions to 3e-12 at 10 of 12 points of (17, 80) and to 9e-15 at 4 of 5 of (25, 120): hit, and tighter than the 1e-9 forecast. Not forecast: Newton fails at e = 0.04 and above (D <= 27) at both truncations.
- R2 took about 1900 s for its first point, longer than the 10:30 finish: miss by the start residual, which needs `--nt=30` to converge.
- Branch 2 has no end in the resolved range, and whether it ends is not decided: hit.
- No meeting with solutions 2-4 in the resolved range: hit.
- Step 2's mechanism sentence was wrong: E_k does not become a free unknown. E_k has a simple pole at e_k (h_k does not vanish, resonance table), and omega has none above the bounds. The omega forecast stands, the mechanism does not.
- Not forecast, found at 13:30: the resonance probe, which showed the pole in E_k. Its runs are 11 solves per k, a few minutes in all.
