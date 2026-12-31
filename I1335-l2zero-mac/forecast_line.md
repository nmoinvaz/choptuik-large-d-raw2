# Forecast for the coordinator's line (modes against <F^2>/2 + e), written 2026-12-31 between 08:01 and 08:03 UTC (clock before and after), before any run

1. *What is forced.* The period condition (LADDER_LAW.md, tail form) reads <F^2>/2 + e = 2k - 2 + arg(tau)/pi, tau the tail's own factor. So the sum goes up by 2 per
   solution by construction, and M - sum = 1 - arg(tau)/pi once M = 2k - 1 is put in. Without an echo r^2/2 = j - 5/4 + odd powers of 1/r (F1133), so M - sum = 5/4 - ...
   once M = j is put in. Not forced: the two counts, that is one growing mode per half turn of the phase in both families, and the whole number in the offset.
2. *Counts j = 6 to 10 at infinite D:* j growing modes each, all real, by winding and by sign changes. Any other number breaks the line.
3. *Finite D:* the variable is J = (n/2) x/(1 - x) in place of <F^2>/2 (without an echo J = R^2/2, exact). Without an echo M - J at D 12 and 22 lies within 0.3 of its value at
   infinite D at the same number. With an echo J + e keeps the same remainder as a function of omega; at D 12 omega is 2.2 to 2.6, below the range at infinite D, so I expect
   0.4 to 0.7 for solutions 1 and 2. Toward D = 3 the line must fail: there J = j + 1/2 and M = j, so M - J = -1/2.
4. *The drift* is arg(tau): it must match the turns of tau measured from solves on both sides of a solution (LADDER_LAW.md) at k = 8 to 28 within 0.05.
   It will NOT tend to 5/4, so the two families part for high numbers. Against -2 Re nu(i omega) in place of the sum the drift should be smaller, about a third.

## Found while reading, before 08:03 UTC and before any run

`no_echo_modes.csv` numbers the solutions from j = 0, and its j = 0 is r = 1, with the rates 0 and 1 only: no growing mode besides the shift of time. `no_echo_phase.csv` calls the same
solution number 1. `one_line.py` takes "M = j" from the first and "number" from the second, so its column M is one too high for every solution without an echo.
With M = number - 1 the remainder is -0.500, -0.316, -0.217, -0.153, -0.108 for numbers 1 to 5, against +0.70 to +0.90 with an echo. The one line is then two, about 1.2 apart.
New forecast for the runs: index 6, 7, 8, 9, 10 (r = 3.4781, 3.7488, 4.0024, 4.2413, 4.4682) have 6, 7, 8, 9 and 10 growing modes besides 0 and 1.

## 08:04 UTC (time of the file): outcome of the counts, and a second forecast before looking at solutions 110 and 125

Counts by winding: index 6, 7, 8 have 6, 7, 8 growing modes besides 0 and 1 (windings 8, 9, 10). So M = number - 1.
Drift with an echo: (M - sum) rises by 0.0388, 0.0345, 0.0307, 0.0272, 0.0234, 0.0205, 0.0174, 0.0152, 0.0123, 0.0097 per five solutions from 50 to 100. That is no drift without end: a
line through these steps reaches 0 near k = 119. LADDER_LAW.md's first order for the tail's own factor, arg tau ~ sqrt(omega) sin(omega ln(4/3) + pi/4), has its turning point near
omega = 14; seen here is about 16.5. Forecast: M - sum at 110 is 1.861 +- 0.003 and at 125 is 1.867 +- 0.008, and beyond about 120 it comes down again.
