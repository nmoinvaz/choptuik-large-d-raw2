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

## 13:25 UTC, score of the 09:50 dd forecast and the next bisection

Score of the 09:50 forecast: p_c in [-1e-7, 1e-7] held (2.6e-8), side monotone held, but "both ends hold echo 2.3892 for at least 9 swings" failed:
both ends held 4 peaks and 5 echoes, the same as p = 0. Cause: the side flag was "first peak outside [.052, .1]". A run at p
near 2.6e-8 dips below .052 and then collapses anyway (peaks .0526 .0485 .0665 .414 at p = 1.6e-8), so the bisection
converged on where peak 6 crosses .052, not on a fade/collapse boundary. The coarse f64 scan (r2/full_coarse_f64.log) shows the real outcomes:
p <= -1e-6 fades (peaks fall monotonically to .001), p >= 1e-6 collapses.

Forecast, bisection with low = .02 (fade means a peak below .02), dd, J 80 c .25 d .05 floor 1, bracket -1e-6 .. 1e-6, tol 1e-16:
- p_c in [-2e-7, 1e-8] (from the symmetric deviation of peak 3 at +-1e-6, estimate -5e-8)
- both ends hold at least 9 peaks within 2 % of .0545 and echo within 1 % of 2.3892
- 14 to 16 rounds, 35 to 60 min.

## 15:38 UTC, score of the 13:25 forecast and the cone restart

Score: p_c = -1.0102e-9 (in [-2e-7, 1e-8], held). 14 to 16 rounds, 35 to 60 min: 15 rounds, 136 min (failed, rounds took 8
min because fade runs go to 100k steps and the machine was loaded). Both ends hold at least 9 peaks: failed. The ends agree
to 4 digits through 7 peaks (.05451 .05450 .05450 .05431 .05221 .04648 .04237) and then one fades, the other stops at the step cap. Peaks within 2 % of
.0545: 4 (p = 0 gives 4); echo within 0.2 % of 2.3892: 5 (p = 0 gives 3).

Reading: the shared drift of the peaks does not come from the tuned p (both ends have it), and the hi end ends at the step cap, so
time stops near the aimed u*. Hypothesis: the aimed u* from the f64 ray run is early, the edge law then shrinks the edge too soon.

Forecast: trace the cone again from the tuned ends (recone), the aimed u* moves by 1e-4 to 1e-3 relative to the time from the
first crossing, and a bisection with the new cone in [p_c - 1e-8, p_c + 1e-8] holds at least 8 peaks within 2 % (4 more than now).
If the held peaks stay at 4, the cone is not the cause and J, d or c is.

## 17:53 UTC, score of the 15:45 forecast and step 3 rays

Score: aimed u* moved by 7e-6 (forecast 1e-4 to 1e-3 relative: the shift is smaller), the tuned p_c moved from -1.0102e-9 to
+5.130e-9 with the new cone (a change of 6.1e-9 against the final width 5e-14), peaks held within 2 %: 5 (forecast 8: failed;
r3 gave 4), echo within 1 %: 6 of 6 (r3: 6 of 6). Both ends still end at 7 peaks, one fades, the other at the step cap. The cone
is not the whole cause; each cone iteration moves p_c by about 6e-9 and gains one peak.

Forecast, step 3 rays (f64, J 80, c .25, d .05, floor 1, edge on the light ray, tol 1e-10, bracket from the issue): each of
s2_a, s2_b, s2_c finds a change of side in its bracket, and the ray-run history holds echo 2.9026 for 3 to 4 swings, then leaves
for echo 2.39 (solution 1) in at least one of the three; f64 noise limits this to 4 or 5 swings. 3 to 8 minutes each.

## 17:55 UTC, score of the step 3 ray forecast and the dd fixes of solution 2's families

Score of the ray forecast: s2_b and s2_c found a change of side in the issue's bracket (b: p 8.064e-8, c: -3.9296e-7), 46 and 50
s each, echo 2.9026 holds for 3 swings (the forecast said 3 to 4); neither ray-run ends shows echo 2.39. s2_a: the issue's bracket has no change of
side (both ends collapse, one through a dip to .0299); a scan of the data on the light-ray edge (in/cone/scan_a.txt) alternates fade and collapse
between -1e-3 and -4.5e-4. The ray stage with bracket -1e-3 .. -5e-5 gave p -4.2935e-4 (a change of side, 59 s). Used for family a, with that
bracket named in the notes.

Forecast, dd fix per family (J 80, c .25, d .05, floor 1, cone of its ray stage, bracket +-5e-7 about the ray's p, tol 1e-13):
- p_c lies within 3e-7 of the ray's p (b, c) and within 3e-6 (a).
- Echo 2.9026 holds for 6 to 8 peaks in each (the three growing modes are not tuned; one strength tunes the largest only), and
  none of the three ends with echo 2.39 and peak .0545 for two half echoes: the other two modes grow by 8 to 10 (rates 2.05 and 2.81 per
  unit time) before the cone's time runs out. This is the forecast of the task restated; it may be wrong.
- 8 to 12 min per family (15k to 40k steps, 10 rounds).

## 21:06 UTC: plain pulse, D 12, light-ray edge, f64 (step 5)

Data: a Gaussian shell, r0 .2, width .07, amplitude p, `plain_pulse.py`; `one_strength.py ray`, tol 1e-10, J 80.
- A change of side exists between p = .02 and p = 2 (fade below, collapse above): 90 %.
- The tuned ends show echo 2.39 (within 1 %) for at least 2 half echoes: 55 %. Echo 2.90 for at least 2: 15 %. Neither: 30 %.
- The first peaks are not .0545 (the pulse is not solution 1's data); the peaks approach .0545 after the first 2 swings if it ends on solution 1.
Scored when the run ends.
