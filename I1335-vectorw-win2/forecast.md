# forecasts and scores (times UTC, from date -u)

Task start 2026-12-29 18:14.

## F1, sampling (written 18:23)
11 backgrounds (light_rays.py sample, Nq 400 at D <= 3.4, 240 above, refine 20), 5 at a time, one thread each.
Forecast: all done within 40 min; slope_miss of each new one within a factor 3 of the stored one at its D.

## F2, the answer (written 18:23, before any vector wave was run)
In psi = Omega / r^n the vector type obeys the test field's equation with a^2 Lam replaced by a^2 Lam - n^2 (a^2 - 1), Lam = l (l + n - 1).
The added term is lower order in l and lowers the barrier where a > 1. Forecast:
- large l (>= 16) at D 3.2 to 3.4: the rate tends to n/2, within 0.01 of the test field's;
- small l: the vector rate lies above the test field's;
- growth at D 3.5 and 3.55, at D 3.6 possibly at l = 2 to 4; none at D 3.8, 4, 5 (the stored grid rate at D 4, l = 2 is -0.68);
- so growth ends between 3.55 and 3.8 for the vector type, at or above where it ends for the test field;
- l = 2 grows where the test field does, and possibly at one D more (3.55 or 3.6).
F1 score (18:32): all sampled by 18:32 (met). Two states failed ("not finite", at refine 20 and 60): lift1231_D3.2000_M320 (refine 20, 60) and
lift1231e_D3.6000_M192 (refine 20, 60), replaced by lowDhm_x0.000625-0.95_D3.2000_M192_rn and, with lift1231 M160 as the first, lowDvh_D3.6000_M128.
slope_miss of each new one equals the other count's at its D (vector_waves_slope.csv) (met).

## F3, the scan (written 18:33)
Pilot: D 3.2 l 2 and D 3.5 l 2 with the three checks took 126 and 140 s; D 3.2 l 24 is over 180 s after 14 of 60 iterations.
Forecast: m1 (88 runs with checks) done in 120 min on 5 processes, m2 (88 runs without) and Omega (12) in another 45 min: all by 21:30.
Pilot result against F2: at D 3.5, l 2 the vector rate is -0.046 where the test field's is +0.104 (F2's "vector above test at small l": missed there).

## F4 (written 2026-12-29 20:11 UTC): the failed large-l check
`score` fails at D 3.3 and 3.4: the vector rate at l = 24 is n/2 - 0.0142 and n/2 - 0.0143 (bar 0.01). The test field has
the same values there and reaches n/2 - 0.002 and n/2 - 0.003 at l = 64 (ring_waves_rates.csv). Forecast: the vector rate
at l = 64 is within 0.004 of the test field's at l = 64 at D 3.2, 3.3 and 3.4, so within 0.01 of n/2. If it is not, the
shortfall is the vector term's own and the rate relation needs another look. Time: under 20 min on 3 processes.
F4 score (21:27): the vector rates at l = 64 are 0.597254, 0.648222, 0.697200, within 0.0002 of the test field's (met);
D 3.2 took 4562 s, D 3.3 1191 s, D 3.4 681 s (time forecast of 20 min: missed).
