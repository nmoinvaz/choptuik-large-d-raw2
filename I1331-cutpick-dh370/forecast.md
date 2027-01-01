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

## 22:21 UTC, scores of the 17:55 and 21:06 forecasts; untuned dd runs of solution 1

Score of the 17:55 forecast: p_c within 3e-7 of the ray's p: b yes (8.1e-8), c no (3.96e-7), a no (the reopen stage widened the bracket and
found a change of side at 7.5e-6, 4.4e-4 from the ray's p). Echo 2.9026 for 6 to 8 peaks: failed, 4 peaks (3 echoes) in each. No end
with echo 2.39: held. Time 8 to 12 min per family: failed (42, 45 and 72 min; the step cap and the machine's load).
Score of the 21:06 forecast: a change of side between .03 and .1 (held), but the side flag needed 4 tries (peak thresholds .1, .3, .39, .4 each
gave a bisection on a peak crossing, not a boundary; collapse at 1 - g > .7 did give one). The ends do not show echo 2.39 or 2.90: failed both
(30 % case "neither"); they hover at peaks .35 to .44 for 12 swings with echo near 0.

Forecast, p = 0 (untuned) solution 1 in double-double, both cones: echo 2.3892 within 1 % for 3 to 4 half echoes (the check run shows the first 2 exact).

Score (22:28 UTC): untuned dd runs hold echo 2.3892 within 1 % for 6 half echoes and peaks within 2 % of .0545 for 4 (cone 2: 5), the same as the tuned ends: forecast 3 to 4 echoes failed. Tuning adds 0 half echoes; the bar of step 2 cannot be met by tuning at this edge law.

## 22:29 UTC: untuned (p = 0) double-double runs of solution 2's three families

Forecast: each holds echo 2.9026 for 3 to 4 half echoes with peaks .0766 .075 .070 .065, the same as the tuned ends (tuning one strength
does not extend them, as for solution 1): 75 %. An untuned run that holds fewer echoes than its tuned end: 20 %.

Score (22:41 UTC): untuned s2 runs (r19) hold 4 peaks, echo 2.9026 2.9026 2.9038 and the same peaks as the tuned ends: held (75 %). The tuning of one strength adds nothing to solution 2's data either.
All of these end at the step cap (90000 or 150000), not by physics.

## 22:40 UTC: the step-cap ends of solution 2's brackets with a cap of 900000 steps (r20)

Forecast: p tuned in s2_b (hi end), s2_c (lo end), s2_a (lo end), up to 60 crossings, 20 to 35 min each in parallel. Echo 2.9026 holds for at least 5
half echoes in each (the other modes grow by 13 per half echo only after the 2.9026 modes saturate?) and then the run leaves 2.9026: 50 %. It leaves
for echo 2.39 with peak .0545 for two half echoes in at least one: 10 %. It runs to the end of the cone (u*) still on 2.9026 with 8 or more half echoes: 25 %.

Score (22:55 UTC): r20 ends: s2_b fade at 6 peaks (peaks .0767 .0752 .0697 .0662 .0399 0), s2_c fade at 6 (.0342 then 0), s2_a collapse at 5. Echo 2.9026 held 3 half echoes (4 peaks), not 5: the 50 % case "leaves 2.9026" held in kind but at 4, not 5 or more. Echo 2.39 with peak .0545: none (10 % case did not occur). Run to the end on 2.9026 with 8 or more: no (25 % case did not occur). Each run took 5 to 14 min, not 20 to 35, since the runs ended by fade or collapse before the cap.

## 23:06 UTC 2026-12-30: round 2, t5's time-shift conjecture and in-flight aim

Test 1 (p = 0, solution 1 data, u* moved by 1e-4, 1e-5, 1e-6 on a periodic cone template; f64 J 80, then double-double): the peak at which |peak/.0545 - 1| first exceeds 4 % moves by 1.9 +- 0.5 half echoes per decade. Forecast: conjecture holds 45 %. The solution inside does not depend on a characteristic edge, so the edge only acts through resolution and the polynomial's global coupling; I expect a weaker dependence than 1.9 per decade (0.5 to 1.5) in 35 %, none in 20 %.
Test 2 (in-flight aim, d .05 vs .1, p = 0): the first four crossings agree to 1e-9 or better (the old cones: not measured at d .1): 60 %.
Item 1 (planted case with in-flight aim, dd, tuned vs untuned): at least 5 half echoes gained: 25 %. Time per dd bisection about 45 min with 4 workers.

### Score, 23:21 UTC 2026-12-30 (r21 float64, r22 double-double)
Test 1: the forecast gave 45 % to the conjecture holding. It did not: the 4 % point moves 0.5-0.6 (float64), -0.05 (dd, +) and 2.3 (dd, -) over two decades, against 3.9. Closest to "none" (20 %). Stopped there, as the task says. Test 2 and items 1-4 not run.

## 23:24 UTC 2026-12-30: round 3, causes of the common drift at peaks 5 to 7 (.0535, .0467, .0446) at the tuned strength (cone2, p 5.12987305574399...e-9, dd)
Cap 02:20 UTC. Each run once, J 80 c .25 d .05 as r4 unless named; a run holds within 2 % if its peaks 5 to 7 stay in .0534 to .0556.
- (a) J 80: reproduces r4's peaks .0545 .0545 .0545 .0545 .0535 .0467 .0446 to 4 digits: 95 %.
- (b) J 120: removes the drift (holds within 2 % at least 2 half echoes longer than (a)): 30 %. Leaves earlier by the growing mode if p* moved: 40 %.
- (c) c halved: removes the drift: 20 %.
- (d) d = .1: removes the drift: 5 %. The interior does not depend on the edge, so it should reproduce (a) to 3 digits: 50 %.
- (e) --aim=1: removes the drift: 15 %.
- (f) --aim=1, d = .1: removes the drift: 15 %.
Any one of the six holds 2 half echoes longer than (a): 45 %. None of the four is the cause: 55 %.

### 00:06 UTC: scores of the six runs (r31) and the two extras
Scores: (a) reproduced r4 to 4 digits (95 % forecast: right). (b) J 120 did not remove the drift (30 %: wrong side). (c) c halved gave the same peaks and echoes as (a) to 4 digits (20 %: wrong side). (d) d = .1 made it earlier and ended in collapse (5 %: right). (e) and (f) made it earlier from peak 2 (15 % each: right). The first aim of --aim=1 is made from crossings 1 and 2 and moves u* by 8.6e-3 because crossing 1 is the start-up swing.
Probes (r32): the peak of 1 - g over x <= 1/m is cut at the edge's neighbor; max over all x gives .05450 .05451 .05451 .05451 .05456 .05002 .04744 for (a), and the max over x <= .5/m is .017, so the peak sits at the cone, near x = 1/m, not at the center.
Extras, one line each, launched when the four probe runs finish:
- (g) d = .025 (all else as (a), --probe=1): the drift sets in later than in (a), holds within 2 % 2 half echoes longer by the all-x peak: 45 %.
- (h) d = .0125: as (g): 40 %; if the drift is an edge effect, (h) is at least as good as (g): 60 %.
- (i) --aim=1 --aimfrom=3: the early drop of (e) is gone and (i) matches (a) to 3 digits through peak 4: 60 %.

### 00:45 UTC: scores of the extras (r33) and the next four single runs (r34)
Scores: (g) d .025 and (h) d .0125 did not hold longer than (a) by the 2 % bar (45 % and 40 %: wrong). (i) --aim=1 --aimfrom=3 matched (a) in peaks 1 to 4 to 4 digits and gave no fade at peaks 5 to 7 (.0546 .0557 .0943, collapse): 60 % right on the first part. The aimfrom=2 of the six runs was an off-by-one of mine: t5 said "after the second crossing" and I aimed at the second, from the start-up swing. (i) is the (e) of the task, and (f') below the corrected (f).
Next, single runs at 2.38919 echo, one line each (not a bisection; p values chosen to place p* of the aimed edge):
- (f') --aim=1 --aimfrom=3 --d=.1 at the tuned p: matches (i) to 3 digits through peak 4, ends in collapse: 55 %.
- (j) (i) at p = 0: stays within 2 % at least to peak 6: 40 %.
- (k) (i) at p = 2.5e-9: ends in collapse before peak 8: 70 %.
- (l) (i) at p = -2.5e-9: ends in fade, peaks 5 to 7 below .0535: 55 %.

### 00:56 UTC: scores of r34 and the tuning of the aimed edge
Scores: (f') collapse, peaks .05451 .05450 .05447 .05247 .08412 .41167, not matching (i): d = .1 still drifts earlier (55 %: wrong). (k) collapse before peak 8 (70 %: right). (l) fade, but the peaks 5 to 7 are .05446 .05392 .04767, not below .0535 (55 %: wrong in detail). (j) p = 0 holds .0545 for 6 peaks, 7th .05439, 8th .05298, fade: 40 % for "within 2 % to peak 6": right, and it holds 8.
Reading: with the edge aimed in flight from the third crossing the strengths -2.5e-9 and +2.5e-9 end on opposite sides, p = 0 fades after 8 half echoes, so p* of the aimed edge is within about 3e-11 above 0, not at 5.13e-9. Item 2's letter (tuned (a) vs a variant holding 2 more half echoes) is not met by a single run, but the aimed edge without tuning already holds 8 against (a)'s 5, so I tune it, time-boxed to 02:05 UTC, from the bracket 0 to 1e-9.
Forecast: p* in (0, 3e-10): 80 %. After 5 rounds (width 1.6e-13) the tuned run holds 2 half echoes longer than p = 0 (to peak 10): 55 %. The bar of 5 more than untuned needs width about 8e-17, 8 more rounds: not reached by the cap: 85 %.

### 01:57 UTC: the tuned aimed edge, stopped at width 1.28e-14 (5 rounds, 02:05 cap near)
Bracket from r35 (lo 6.4256e-12 fade, hi = lo + 1.28e-14 collapse) run in full, one run each (r36). Forecast: lo holds 8 half echoes (inner cut) and ends by fade: 60 %; hi holds 8 and ends by collapse: 60 %; the tuned pair holds 3 or more half echoes longer than (a), so item 2's bar of 5 more half echoes than untuned (untuned holds 5, with 7 at p = 0): not met: 85 %.

### 02:10 UTC: scores of r36
Scores: lo ends by fade holding 7 inner peaks (60 % for 8: wrong by one); hi ends "past u*" at 10 peaks, not by collapse (60 %: wrong); the pair holds 0 half echoes longer than p = 0, the bar is not met (85 %: right). Both ends equal p = 0 to four digits.

## Round 4 (start 2026-12-31 02:15 UTC, cap 4 hours)
### Step 1: single runs at p = 2.5e-11, 3.5e-11, 4.5e-11 (--aim=1 --aimfrom=3, J 80, c .25, d .05, floor 1, dd), r41
- p = 2.5e-11: first peak to leave .0545 by more than 2 % is downward (fade): 65 %.
- p = 3.5e-11: holds at least 8 half echoes: 55 %. Peaks 1 to 7 within 1 % of .0545: 80 %.
- p = 4.5e-11: first peak to leave is upward (collapse): 65 %.
- The three have the same first-deviation sign: 15 %.

### 02:23 UTC: scores of step 1 (r41), forecast of step 3
Scores of step 1: 2.5e-11 fade, first peak off the band is peak 9 (.04827, -11 %), 8 held (right). 4.5e-11 collapse, first peak off the band is peak 9 (.05886, +8 %), 8 held (right). 3.5e-11 holds 8 (peak 9 .05296, -2.8 %, fade; 8 or more: right, 55 %). The three signs differ (right, 85 %). p* is in (3.5e-11, 4.5e-11): peak 9 interpolates to 3.76e-11.
Step 3, aimed edge, bracket 3.5e-11 / 4.5e-11 to width 1e-20, 4 runs per round (r42, one_strength.py fix --ref=.0545):
- 13 rounds finish before 05:15 UTC: 55 %.
- Both ends in full hold at least 15 half echoes (8 + 8 for the factor 1e9 / 13.3 steps), side -1 and +1: 60 %. Exactly 7 + 5 + 1 per factor 13.3 of the width is the bar: 7 + 5 + log(1e-11/1e-20)/log(13.3) = 15.5, so about 16 half echoes.
- A run ends by u* or the step cap before its peaks leave (side 0) at some round: 25 %.

### 03:11 UTC: scores of step 3 (r42)
The bisection ran 13 rounds from width 1e-11 to 8.2e-21 (02:23 to 03:10 UTC, 2844 s with the two end runs): finish before 05:15 UTC, right (55 %). The ends are side -1 (fade, 20 peaks) and side +1 (collapse, 19 peaks): both ends in full hold 16 half echoes (peaks within 2 % of .0545, `one_strength_audit.py`) and the echo 2.3892 holds within 1 % for 17: at least 15, right (60 %), and my estimate of 16 was right. No run ended by u* or the step cap before its peaks left, no ZeroSide or BadEnds: right (75 %). The expression "7 + 5 + log(...)" above was badly written (it gives 20, not 15.5); the number compared is 8 + log(1e-11/8.2e-21)/log(13.3) = 16.1.
Bar: at least 5 more half echoes than untuned (7 held, so 12): met with 16, i.e. 9 more. One more for each factor 13.3 of the width: 8.2e-21 against p* = 3.79e-11 is 13.3^8.5, so about 8 or 9 more were expected: 9 seen.

## Step 4 (03:12 UTC): solution 2's three families, aimed edge, r43
Single runs at p = 0, +1e-9 and -1e-9 of s2_a, s2_b, s2_c (`--aim=1 --aimfrom=3 --per=2.90256 --ref=.0771`, J 80, c .25, d .05, floor 1, dd, step cap 900000, end 30), three at a time. The template's q is exp(-2.90256/2) = .2343 from the cone's period; once three crossings exist q is measured.
- The cone's template period comes out within 1e-3 of 2.90256: 85 %.
- p = 0 holds at least 5 half echoes within 2 % of the first peak (.0771) in each family: 45 %. (The earlier wrongly aimed runs held 3 or 4.)
- p = +1e-9 and -1e-9 end on opposite sides (first leaving peak) in at least 2 families: 55 %. In all three: 30 %.
- A run ends by u* or the step cap before the peaks leave band: 20 % per run.
- At least one run holds 8 half echoes: 25 %.
- Three growing modes of solution 2 (factors 7.2, 19.6 and 59 per half echo) mean that one strength cannot tune the families, so the first peak to leave will not show 13.3 per half echo: the first leaving peak at +1e-9 and -1e-9 comes at the same half echo +-1 in each family: 50 %.

### 03:40 UTC: scores of step 4 (r43), forecast of the wide scan (r44)
Scores: the template period came out at 2.9026 (echoes 2.9026 in all nine runs: right, 85 %). p = 0 holds 1 half echo in all three families, not 5 (wrong, 45 % for 5). The +-1e-9 runs end on the same side as p = 0 (all fade), peaks 1 to 3 equal to four digits: opposite sides in 2 or more families: wrong (55 %). No run ended by u* or the step cap (right). None holds 8 (right).
Forecast, s2_b aimed edge at p = -1e-3, -1e-5, -1e-7, +1e-7, +1e-5, +1e-3 (r44, three at a time, same options as r43):
- Peaks 1 to 3 differ from p = 0 by more than 1 % at +-1e-3: 80 %; at +-1e-5: 35 %; at +-1e-7: 5 %.
- At least one of the six ends in collapse: 55 %.
- At least one holds 3 half echoes within 2 % of .0771: 25 %.

### 03:44 UTC: round 4 part 2 (t5: final-outcome side, q auto, wide scan, bisection, ends read), cap 08:40 UTC
Observed before this entry: s2_b p = -1e-3 collapses (peaks .09385 .40008), -1e-5 collapses, -1e-7 collapses (4 peaks, third .07589), +1e-3 fades (.07305 .06074 .00339), and p = 0 and +-1e-9 fade. So s2_b's p* lies in (-1e-7, -1e-9), with collapse on the negative side. Runs of r44 with aimfrom 3 measure q from the last three crossings already, so --q=auto changes a run only where the measured q leaves .15 to .40.
Test of --q=auto on solution 1's data (r45), p = 0 and the lo end of r42 (3.7886796894208e-11): same peaks to 5 digits as r42 and the untuned run of r42, so 7 and 16 half echoes held: 90 %.
Scan, aimed edge, final-outcome side, p = +-1e-7 .. +-1e-3 by decades (r46), s2_a and s2_c, plus s2_b's missing points:
- s2_c changes outcome between +1e-9 and +1e-6 (its fifth peak rises with p, slope 7.5e5 per unit p, p* about +6e-8 by a linear read): 65 %; s2_c collapses at some negative p instead: 15 %; no change within 1e-3 either sign: 10 %.
- s2_a (fifth peak flat to 4 digits at +-1e-9) changes outcome within |p| <= 1e-3: 85 %, and with |p| >= 1e-6: 75 %.
- Each of the three families has exactly one change of outcome along the scan: 70 %.
- No run ends in steps or past u*: 85 %.
Bisection and ends (part b, c): width 1e-20 reached for each family; each tuned end shows at most one settling stage; at least one of the three families settles at .0545 within 2 % and period 2.3892 within 1 %: 70 %; all three: 55 %. Settled half echoes held per end: 6 to 12 (13.3 per half echo from a width ratio of 1e-12 gives 11 after the settling): 60 % within 6 to 12. A family that settles elsewhere (period away from both 2.3892 and 2.9026 by 3 % or more): 12 %.

### 03:57 UTC: scores of r45, scan so far, forecast of the bisections (r47)
r45 (--q=auto on solution 1's data): p = 0 holds 7 half echoes with peaks and 12 crossings equal to r34's run to 9 digits; the lo end of r42 holds 16 with the peaks of r42's lo end to 5 digits. The forecast (90 %) held. The measured q went outside .15 to .40 only at the last crossings of p = 0 (.466), after the run had left solution 1.
Scan so far: s2_b collapses at p = -1e-7, -1e-5, -1e-3 and fades at -1e-9, 0, +1e-9, +1e-7, +1e-5, +1e-3, so p* in (-1e-7, -1e-9). s2_a and s2_c fade at 0 and +-1e-9 and collapse at +1e-5, +1e-4 (and +1e-3), so p* in (1e-9, 1e-5); s2_a fades at -1e-4 and -1e-3, s2_c ends past u* at -1e-4 and -1e-3 (side 0). Forecast: s2_c's change at positive p (65 %) held; s2_a's change was forecast within |p| <= 1e-3 with |p| >= 1e-6 (75 %): it is at 1e-5 or below (the 1e-6 and 1e-7 runs pending).
Bisections, from the narrowest bracket of the scan to 1e-20 (4 processes in all): s2_b first with 2 processes, rounds of factor 3: 28 rounds of 3 to 6 min, done in 1.4 to 2.8 h: 70 %. No ZeroSide or BadEnds in s2_b: 75 %.

### 07:20 UTC: scores of the bisections, forecast of the ends (r50)
Scores: width 1e-20 was not reached (forecast 70 % for b in 1.4 to 2.8 h: wrong). Probes near p* took 7 to 20 min with the machine at load 10 to 12, not 3 to 6 min. Stopped at 07:14 UTC by the clock: b 19 rounds (width 8.5e-17, p* -1.36229e-9), c 20 rounds (9.4e-14, 1.50936e-9), a 13 rounds (1.1e-10, 9.5221e-7). No ZeroSide or BadEnds in any log (right, 75 %). Every ending of the scan was fade or collapse except s2_c at -1e-3 to -1e-5 (past u*, side 0).
Forecast, both ends of each bracket in full (r50; a follows when a slot frees):
- Each end holds solution 2 for 1 half echo (peaks .0771 then 3 % off), as in the scan: 80 %.
- At least one family settles at peak .0545 within 2 % for at least 2 peaks after the first leave, with half echoes within 1 % of 2.3892: 55 %. All three: 35 %. (The width is only 1e-7 to 1e-5 of p*, so at best 4 to 6 half echoes held after settling.)
- At least one family settles elsewhere (peaks and period away from both solutions by more than 3 %): 30 %.
- The two ends of a family differ in peaks by less than 1 % up to the last half echo they share, and end on opposite sides: 85 %.

### 07:43 UTC: scores so far of r50, forecast of the J 120 control (r51)
Ends so far, J 80: s2_c lo fade (peaks .07658 .07486 .06969 .06593 .03802 .00000), s2_c hi collapse (.07658 .07486 .06969 .06593 .40012), s2_b lo collapse (.07666 .07521 .06969 .06476 .41481), s2_a hi collapse (.07659 .07486 .06969 .06686 .41277). The pair of c differs only in peak 5. Held 1 half echo near .0771, as the untuned runs: right (80 %). No family settles at .0545 (forecast 55 % for at least one: wrong so far). Ends of a family agree in peaks 1 to 4 and end on opposite sides: right (85 %).
Forecast, J 120 of s2_c lo and hi at the same p (r51): peaks 1 to 4 equal the J 80 ones to 1 %: 80 %; the sides at J 120 equal those at J 80 (lo fade, hi collapse): 45 %.

### 07:53 UTC: t5's check of the jump (r52 solution 2's b ends, r53 solution 1's r42 ends), cap 13:00 UTC
New instruction: the two ends of b differ by 8.5e-17 in p and 59 per half echo gives about 6e-8 at peak 5; the ends differ by .38. Find the step where the difference jumps, name the discrete choice, replay it in both ends, bisect again.
Forecast, step by step difference of the central field of b lo and b hi (r52), same run, trace of every step:
- The difference grows smoothly (at most 59 per half echo) until a step where it jumps by more than a factor 1e3: 75 %.
- The jump is at a crossing (an aim: us changes, or the crossing step differs by one between the ends): 45 %. At the clamp of q (.15 to .40): 10 %. At the floor (b against w(1)): 20 %. At the stop rule (fade at peak < .02, collapse at o > .4): 10 %. No jump, the ends really differ by about 1e3 from the start, i.e. a mode growing faster than 59: 15 %.
- The difference at peak 5 of the solution 1 ends (r53, 16 half echoes held) stays below 1e-3 up to peak 15: 85 %.

## 08:35 UTC: linearity of |dF| at crossing 5 with the bracket width (r54)
Family b, rounds 8, 12, 16 of the bisection (widths 1.5e-11, 1.9e-13, 2.3e-15), each pair stopped at step 30000, 2 runs at a time.
Forecast: |dF| at crossing 5 = 5.5e6 x width within a factor 2 for all three (smooth dependence, no jump): 8e-5, 1e-6, 1.3e-8. Each run about 5 min at load 11. The pair at round 8 may differ in the number of crossings by 1.

## 08:45 UTC: t5's no-echo forecast on the plateau after crossing 5 (r55, r54)
r54 (scaling of |dF| at crossing 5 with the width, family b, rounds 8, 12, 16): 5.5e6 x width at rounds 8 and 12 (forecast 5.5e6 within a factor 2: hit).
t5's forecast, r = |d phi / d ln t| = 1.44458 within 1 % and rate 1.68644 within 3 % on two families (J 80 traces of c and a, r55).
My own forecast: the center's d phi / d ln s in the code's own normalization is not 1.44458 (the first look gives .21 on b's lo end) because the code's phi is scaled differently, so the check of r goes through the stationary solution of the code's own equations (Newton from the plateau) and not through the file's number. The rate: the difference at equal steps is dominated by the time shift (rate 1), which explains s^-0.95; at equal s the rate comes out near 1.686 (60 %), otherwise the plateau is not the solution without an echo (40 %).

## 08:55 UTC: t5's uniform-collapse reading of the stay (r56, r55)
Written before the runs finish. The reading: the stay is the uniform collapse j = 0 (r^2 = n/(n+1)), the rate of the difference at equal s is n/(n+1) because the
edge's mismatch counts relative to conformal time eta ~ T^(n/(n+1)), and s is linear in T.
- Floor (b lo, hi at floor factor 1/4 and 1/16, J 80; b at J 120 with the floor kept): mine, 55%: the plateau stays with the same r (within 1%) and
  the rate moves, because the edge is no longer a characteristic and data from outside enters; 30%: nothing changes (the law's b is above the floor on the plateau
  anyway); 15%: the run changes ending class.
- J 120: the plateau's r and the rate agree with J 80 to 0.1%.
- c and a at D 12: sqrt(2n) rc = .9535 within 1% and rate .909 within 3% on both, 85%.
- Another D: r^2 = rate = n/(n+1) at that D (D 8: r .92582, rate .85714). No start at D 8 in this folder (cone files are D 12 only), so not run unless t5 sends one.

## 09:00 UTC: t5's follow-up (exponent of the leaving size, c and a narrowed, a line of starts)
- Floor x1.05 lo/hi, J 120 lo/hi: mine, 80%: same plateau (b = .51317, rc .21321, rate .909 within 1%); edge x moves by 1.05 so F(x) differs only by that map.
- Exponent of s_leave against |p - p*| (b, rounds 8, 12, 16 and the ends, 1% of the field step -0.16256): 1.10 on both sides within .03, 65%.
  Lower: the 1% bar is crossed in the departure's tail, where the departure of the ends is not yet a power of s alone; I expect .02 of bias.
- c and a narrowed by three decades: both reach the uniform state with b = .5132 and 1-g peak .0079, 75%. The 25%: an end collapses or fades
  before the stay (the aim law, q auto, ends the run).
- Line of starts between solution 1 and solution 2's b family, five points: no sharp boundary; a mixed start shows echoes of the nearer solution
  at p = 0 and ends on the uniform state after a threshold in p, 50%; the other 50%: at some mix the end is solution 1 (13.3 per half echo) and a boundary
  falls between two neighbors.

## 09:30 UTC: floor x1.05 and J 120 need their own bisections (r59, r60)
The ends of r56 at floor 1.05 (same p as the floor 1 ends) both fade at crossing 4 with b = .525 = 1.05 w1: p* moves with the floor (and with J), so a control needs its own bisection.
Floor 1.05: p* between -4e-9 and -1.3623e-9 (collapse side below) 70%. After bisection to a width giving 5 peaks, the plateau has the same rc (.2132 within 2 %) and the same rate (.909 within .03), b = 1.05 x .51317 = .5388 within 1 %, 60 %. The edge moves faster than the ingoing ray, so F(1) - F(0) is not -.16256 (the closed form does not apply at the edge), no forecast for it.
J 120 (own bisection, bracket p* +- 5e-10): rc, b and rate as at J 80 within 1 %, 80 %.

## 2026-12-31 23:06 UTC: finish round (t5: finish within two hours); ladder written after launch, before its results
Ladder on c: |p - p*| = 1e-15 and 3e-16 at both ends (r62 lo_d1e-15 and hi_d1e-15 launched 22:42, lo_d3e-16 and hi_d3e-16 22:47 and after), J 80, same settings as the narrowed ends.
- Each ladder run holds the uniform state and leaves at s_leave between the two narrowed points and the old points (4e-12 to 4e-8); the 6-run fit (3 per side at |p - p*| 3.7e-14, 1e-15 or 3e-16, 2.3e-17) gives slope 1.10 within .06 on each side, 60%. A lo end at 1e-15 may end in the other class if p* moved: 10%.
- The narrowed a (r62, 5.4e-14) reaches the uniform state with b = .5132 and a stay of at least 3 decades, 70%.
- Both a ends share 4 peaks with c and b (3 half echoes) and part at the fifth, 90%.

### Scores of the 2026-12-31 round (written at the finish)
| forecast | result | score |
|---|---|---|
| c and a narrowed by three decades both reach the uniform state with b .5132 and 1-g peak .0079 (75%) | c (4.6e-17): b .513166, peak .007863 at s 1e-8, five decades; a (5.4e-14): b .513159, peak .007858, five decades | hit |
| c and a: sqrt(2n) rc = .9535 within 1% and rate .909 within 3% (85%) | c .95343 and .9091; a .95331 and .9091 (rows 1e-8) | hit |
| exponent 1.10 within .03 on both sides, b rounds and ends (65%) | b not narrowed; on c two points per side: 1.168 and 1.054 | not tested as forecast, two-point slopes straddle 1.10 at +.07 and -.05 |
| floor x1.05 and J 120 give the same plateau (80%) | the dd bisection at floor 1.05 stopped twice with no change of side; J 120 not started | not tested |
| line of five starts: no sharp boundary (50%) | not run | not tested |
| fade/collapse ends of a share 4 peaks with b and c, part at the fifth | a: .07659 .07486 .06969 .06686 shared, fifth .04207 (fade) and .40989 (collapse) | hit |
| 3 runs per side on c fit the slope within .06 of 1.10 on each side (60%) | 4 runs per side: 1.1625 ± .0651 (below, +.062 from 1.10) and 1.0587 ± .0446 (above, -.041); leave-one-out half ranges are spreads over runs | mixed: above hit, below .002 outside .06, inside its own half range |
| narrowed a stays at least 3 decades on the uniform state (70%) | five decades (rc within the table of section 12.2) | hit |
| same-p run at J 60 shows the stay (not forecast; added to test the grid) | four shared peaks, then fades with b .5000, no stay (p* moves with J) | not a test of the stay |

## 2027-01-01 01:43 UTC: t5's reading (the stay is the center of a collapse, p tunes the aim); written while the leaving-size runs go
Setting: p = 0 (fade side in p, not tuned), the end point shift ushift is bisected on c (aim 2, template extended, --flat=1e-5); the test of t5 with p far on the collapsing side cannot be run as specified (see the scans below).
- t5's forecast: the critical run of the end point stays on the uniform collapse for decades, with leaving size against |ushift - ushift*| of slope 1.10. Mine: 70%, slope 1.10 within .15 on each side (the p tests gave 1.16 and 1.06).
- Scan at p = 1e-6 (collapse side): mine, 60%, some shift between -1e-3 and +3e-2 gives a fade, so the end point alone tunes the end. (Written after the scans and after seeing them, so not a forecast: none of the shifts fades; the negative ones end "past u*" at -3e-3.)
- Solution 1's data with the same test (p = 0, ushift bisected): stays on solution 1 for more half echoes than c stays on solution 2 (16 or more), then leaves to the uniform collapse, 50%.

## 2027-01-01 02:30 UTC: scores for t5's reading
- t5's forecast (the critical end point run stays on the uniform collapse for decades, slope 1.10 per side): the stay holds (about 3 decades of s at distance 1e-8 from ushift*, rc .2096 to .2187, b .5123 to .5136, peak .0073 to .0080); the slopes are .99 (fade end) and 1.33 (collapse end) over one decade, 0.59 and 0.79 over four decades. Partly met: stay yes, slope 1.10 not pinned. Mine (70%, within .15 on each side): missed on the collapse side (1.33).
- Scan at p = 1e-6 on the collapse side, fade by some shift: mine 60%, missed: no shift from -3e-3 to +3e-2 fades.
- Solution 1's data with the same test: not bisected, no score.
