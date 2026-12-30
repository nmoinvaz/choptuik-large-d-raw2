# Forecast, written 2026-12-30 08:45 UTC (cutpick, #1331), before the step 1 halving runs

Seen before it (scan of solution 1's data c, J 80, 21 strengths in +-2e-6, cone from a ray run): with the edge speed b floored at
w(1) the outcome is monotone in p (fade below, collapse above, b - w(1) >= 0 in every run); without the floor the upper side has
runs with b - w(1) down to -1e2 and nan or blown-up ends.

1. Step 1. With the cone fixed (read from a file) and the floor on, the strength p_c of solution 1's data c, bisected to width
   1e-18, differs between J 60, 80, 100 by less than 3e-9 and between c .25 and .125 by less than 3e-9: the polynomial grid is
   spectral and RK4 is fourth order. Between d .025, .05, .1 it differs by more (edge position changes the samples of the data
   and the resolution), up to 1e-8. The bar (same p_c within the bracket's own width, 1e-18) will NOT be met by any pair: the
   discretization error of p_c is far above the f64 floor. What it can meet is "p_c from two J within the width the swings
   need": 13.3 per swing, so a p_c error of 1e-9 against a bracket start of 1e-6 costs 3.8 swings of 5 expected.
2. Step 2. Tuned to width 1e-17 the echo 2.3892 holds for 9 swings (6 at 1e-9, 5 untuned); not more than 10 because f64 noise
   (1e-16 in F against a growth 13.3 per swing from 1e-16: 13 swings at most).

## 09:50 UTC: score of step 1 in f64, forecast for the double-double bisection

Score of the 08:45 step 1 forecast (6 f64 runs, r1/): the bar (same p_c from two J and two d within the bracket width, 5e-19) is missed,
as forecast. p_c: J 60 2.3e-8, 80 2.7e-8, 100 4.3e-8, c .125 5.6e-8, d .025 7.4e-9, d .1 -9.1e-8, and a repeat of J 80 with another
start bracket 4.0e-9. Forecast spread 3e-9 (J, c) and 1e-8 (d): actual 3e-8 (J, c) and 1e-7 (d), ten times larger. Cause found:
rounding noise of 1e-16 in F grows to 1e-8 before the fourth swing (r1/ and w2/probe.py), so the f64 side function is noise
below dp about 1e-8. The forecast of 9 swings at width 1e-17 (step 2) is dropped: f64 holds 4 to 5 at every width below 1e-7.

Forecast, double-double bisection (one_strength.py --dd=1, J 80, c .25, d .05, floor 1, fixed ray cone, tol 1e-16, 4 processes):
- p_c lies in [-1e-7, 1e-7]. The side function is monotone (no change of side inside the final bracket).
- The two ends of the final bracket hold echo 2.3892 for at least 9 swings (untuned p = 0 holds 4 to 5): the stored cone's end
  time u* is right to about 1e-4, which allows about 8 to 9 swings before the grid runs out ("past u*").
- Run time 25 to 40 minutes (1.9 ms per step, 40000 to 90000 steps per run, 12 rounds).
