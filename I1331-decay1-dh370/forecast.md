# Forecasts for the decay rates of solution 1 (#1331), written before the runs that they name

Written 2027-01-01 10:50 UTC. Seen before writing: one run of `growth_low_d.py rates` at D = 4, grid c, solution 1 (29 s): rates 2.6741
(growing), 0.6139 (light cone), 0, 0, then -0.8947-, -1.7384-, -2.5314-, -3.2299-, ... (complex pairs near -3.27, -4.37, -4.86).
So the D = 4 slowest decaying value -0.89 is NOT forecast. The forecasts below are for D > 4 and for what settles.

F1. D = 4: growth 2.674 and coordinate rates 0 (twice) and 0.614 come out to 1e-3 on two grids (known cases). (90 %)
F2. D = 4: the slowest decaying rate on grid c, -0.8947, settles on a second grid within 0.2 %. (60 %)
F3. D = 5 to 12: the slowest decaying rate with a settled real value stays within [-1.00, -0.75]; at D = 12 it is -0.80 to -0.95
    (task forecast; mine agrees, 55 %). It is real with the field's symmetry (sign change after half a period, "-").
F4. At D = 12 no complex pair has real part above -1.2 that two grids agree on. (60 %)
F5. Modes deeper than the first decaying one (rates below -1.7) do not settle on two grids at D >= 8: the cone's rate
    n/2 - lambda_g (1 + p) argument of notes/GROWTH_LOW_D.md 3 needs p derivatives at the cone, p large for big decay. (55 %)
F6. The measured approach in the evolution (0.32 to 0.38 per half echo at D = 12) lies within 10 % (in ln) of exp(lambda_1 h)
    of the slowest settled decaying rate, h = 1.1946. (40 %)
F7. Time: a state takes 1 to 5 min per grid at D 4 to 6, up to 15 min at D 12 (single process). Solve of a walk step 30 s to 3 min.

## Added at 2027-01-01 11:20 UTC (before the D 4 collapse ladder reaches its fine grids and before D 9 to 12 rates)

F8. D 4 tuned collapse from a Gaussian shell (collapse_d4.py, dx 2e-5, Lg 1e-3): the bisection gets 4 to 5 extrema of phi at the
center before the grid loses the core (60 %). The differences of successive extrema shrink by a factor between 0.10 and 0.40
per extremum (the forecast is the multiplier exp(-0.8947 h) = 0.214 per half echo) in 40 %; a clean exponential (three
successive ratios within 25 % of each other) in 35 %.
F9. Rates at D 9 to 12: the slowest settled decaying rate is real with a "-" sign, between -0.97 and -1.00 (D 8 gave -0.9714); at
D 12 it is above -1.0 (65 %). The second settled rate goes from -1.73 (D 4) through -1.93 (D 8): at D 12 it is -1.95 to -2.05 if it
settles (40 % that it settles). Coincidences of two grids far below the cone's edge are not modes (D 8's -5.49 and -7.14).

## Added at 2027-01-01 12:40 UTC

F10. `collapse_d4.py check` (14 bisection runs and 3 more at dx 1e-4, about 20 to 60 s each, 3 jobs in parallel: plain, --mutate=sign,
--mutate=gauge): the plain check exits 0 (85 %), the two mutations exit 1 (90 % each). Time 6 to 15 min.

## Added at 2027-01-01 12:52 UTC

F11. Four more quadrature grids at D 12 and 10.5 (k 48,22,26,22; l 32,30,28,22; m 32,32,28,30; n 64,22,26,22, each 1 to 2 min): the slowest
real rate at D 12 on the 11 grids (a, b, e, g, h, i, j, k, l, m, n) still spreads by more than 1e-2 (75 %); its median stays within
-0.95 to -1.01 (70 %). At D 10.5 spread above 3e-3 (60 %).

## Added at 2027-01-01 12:56 UTC

F11 scored: D 12 on 10 real values spread -0.9224 to -1.0225 (0.10), median -0.9734. With pieces 40, 48, 64 at points 22, outer 26, coeffs 22 the
rate rises -0.9414, -0.9313, -0.9224 (D 10.5: -0.9706 at 48, -0.9734 at 64, stable).
F12. Grids o 96,22,26,22 and p 128,22,26,22 at D 12 (1 to 4 min each): the rate goes on rising, -0.90 to -0.93 at 128 pieces (50 %);
at D 11 it stays within 5e-3 of its value at 64 pieces (65 %). At D 9 the rate stays -0.9748 within 3e-3 (80 %).

## Scoring, 2027-01-01 13:05 UTC (final)

| F | forecast | outcome |
| :-- | :-- | :-- |
| F1 | D 4 known cases reproduce | yes (growth 2.674078, cone 0.613855, 0 twice) |
| F2 | slowest decaying rate real with a sign change | yes |
| F3 | settled values in -1.00 to -0.75 | yes to D 9.5; D 12 does not settle; extrapolated -0.977 is below the task's -0.80 to -0.95 |
| F4 | no settled complex pair above -1.2 | yes |
| F5 | second rate stops settling at p about 5 | yes (D 6; none from D 7) |
| F6 | fits of aim_tune_zeros near 0.31 | mixed: 0.318 within 3% of 0.3116; 0.376 is 16% off |
| F7 | time per state | wrong: rates under 1 min per grid; solves 3 to 6 min at D 11 to 12 |
| F8 | 4 to 5 extrema, ratio 0.10 to 0.40, clean exponential | extrema 5 yes; ratio 0.094 just outside; clean exponential no |
| F9 | D 9 to 12 slowest rate -0.97 to -1.00 | true to D 9.5 (-0.9745, -0.9756); D 12 not settled, mean -0.961 over 11 grids (outside); second rate did not settle |
| F10 | check passes, mutations fail | first two attempts failed for two causes (5th extremum too noisy, Lg too coarse); final plain exit 0, both mutations exit 1 |
| F11 | D 12 spread above 1e-2, median -0.95 to -1.01, D 10.5 spread above 3e-3 | yes (0.10), yes (-0.9603), yes (9.0e-3 sd, 0.030 range) |
| F12 | rate keeps rising at 128 pieces; D 11 within 5e-3 of 64 pieces; D 9 within 3e-3 | no (-0.9361, not monotonic); D 11 o -0.9577 vs n 64-piece not measured, median stable -0.9768: partly; D 9 yes (range 2.0e-3) |
