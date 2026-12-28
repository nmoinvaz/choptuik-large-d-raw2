# Forecast (written before the runs; score appended after)

## 2026-12-27 16:27 UTC: finite-D sign scans of K(L + i omega) on solution 1, D = 200, 500, 1114, 2002, 10000 and inf
- Time: about 15 min on 2 processes (about 80 evaluations a scan, 0.5 to 2 s each, two boxes, two intervals, one control per state).
- Result: no sign change of det(1 - K) on the opposite-parity line for L in (-0.95, 2.95) at any D (the rate is not 0), one sign change in (-2, -1) near L = -1.38 at D = inf moving by less than 0.2 over the D listed. The control on Im lambda = 0 finds the zeros 0, 1 and lambda_phys (2.00 to 2.04).
- What would surprise me: a sign change in (-0.95, 0.5) at any D.

## Score (written after the runs; times by uptime, since date -u jumped by 7.5 hours)
- Time: forecast 15 min; the scans took about 90 min of wall time, in 8 restarts: a scan at D <= 200 costs 2 to 6 s a point (the elimination solve), not 0.5 s, and 6 jobs shared 8 cores. Wrong by a factor of 6.
- Result, part 1 (no sign change in (-0.95, 2.95) at any D): right, at the 11 D tried.
- Result, part 2 (the rate in (-2, -1) moves by less than 0.2): wrong. It moves by 0.28 from D = inf to 70 (-1.3817 to -1.106), reaches the pole at L = -1 near D = 50, and no real zero is found below 70.
- Result, part 3 (control finds 0, 1 and lambda_phys 2.00 to 2.04): right at the 6 D tried; the zero at 0 is off by 4e-3 at D = 45.05 and 6e-3 on solution 2, so the control bar had to be 1e-2 and not 1e-4.
- Also wrong: I did not forecast that the sign of det(1 - K) is rounding to about 1e-3 in L at D <= 200 (the zero came out as a dyadic fraction), so the scan refines each zero by secants.
