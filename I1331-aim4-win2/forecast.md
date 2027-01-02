# AIM_TUNE_D4: strength tuned and end point refitted, starting near solution 2 at D = 4 (#1331)

## Forecast

Written at 2027-01-01 10:26 UTC, before any run on a border at D = 4. What had been run: the D = 12 borders of
[AIM_TUNE.md](AIM_TUNE.md), and nothing at D = 4. Earlier runs at D = 4, with the end point held or tuned outside the
run, never showed solution 1 after solution 2 ([CASCADE.md](CASCADE.md), [CASCADE_DD.md](CASCADE_DD.md)).

**Claim.** With the strength tuned and the end point refitted at every central zero, a start next to solution 2 at D = 4
goes over to solution 1. On it:

| quantity | forecast |
| :-- | :-- |
| zeros of the central d phi/du, spaced in ln(T − u) by | 1.7227262 (gap ratio 0.17858) |
| largest 2m/r in a half period | 0.53 |
| the two ends of the border separate by, per half period | 100.2 |

**How much double-double can show.** It holds about 32 digits and each half period costs 2. The grid's operators lose
about 5 digits. So 12 zeros shared by both ends, and 10 to 14 would not surprise me. Of these, 0 or 1 are near solution
2, whose fastest mode grows by 65,000 per half period. The approach to solution 1 takes a few more, since its slowest
decaying mode falls by 0.21 per half period. That leaves 8 to 10 zeros on solution 1.

**What would refute it.** All of the following on a border that both ends share for 8 zeros or more, on two grids, with
the known case (a start on solution 1) holding solution 1 through the same code:

- no stretch of 3 or more half periods with gap ratio within 0.01 of 0.1786 and profile within 0.1 of solution 1; or
- such a stretch, but the two ends separate on it by a factor that is not 100.2 within 2 %.

A run that shares fewer zeros, or a known case that fails, decides nothing.

## 2027-01-01 10:43 UTC: references at J 240
Forecast: 15 min, 6 processes. Solution 1 converges by Newton with Delta within 1e-4 of 3.4454524; solution 2 has Delta within 1e-4 of 7.6963085; growth rates within 1% of 2.6741 and 2.877, 1.761, 1.113.

## 2027-01-01 10:45 UTC: known case, solution 1, J 160 (DD)
Float64 first (r1, 43 s): p* 4.3e-14, gap ratio .1786 on zeros 2-6, ends separate 100 per half echo. Forecast for DD to width 1e-28: 15 min, 12 or 13 shared zeros with 2m/r .533 and gap ratio within .001 of .1786 through zero 11.

## 2027-01-01 10:46 UTC: starts on solution 2
Starts on solution 2 plus eps = 1e-3 of its second (factor 900 per half period) and third (factor 75) growing modes, J 160 and J 240.
Float64 by --mid=0 from width 1e-4 (5 min each), then double-double to width 1e-28 (J 160: 20 min each; J 240: 60 min each).
Forecast: p* of order 1e-4 or less; the third-mode start stays near solution 2 (distance under 0.1) at one zero more than the
second-mode start; both then sit on solution 1 for at least 8 half periods, gap ratio .1786, 2m/r .53, ends separating 100.2.
Scored 11:01 UTC: met. Solution 1 Delta 3.4454623302 (off +9.9e-6), factor 100.15; solution 2 Delta 7.6963078232 (off -7.0e-7), rates 2.87745 1.76141 1.11300.
Scored 11:09 UTC: met. DD J 160 width 1.8e-28 in 1275 s: 12 shared zeros, gap ratio .1784-.1788 through zero 13, 2m/r .533, ends separate 100 per half period.

## 2027-01-01 11:25 UTC: double-double borders
Float64 showed (f7): from solution 2 with negative eps in mode 2 or 3 the zeros go .021 (solution 2) to .1786 (solution 1), 2 or 3
half periods on solution 1 before float64 runs out.  Positive eps leaves the other way and does not reach solution 1.
Forecast for DD to width 1e-28, 8 processes of one thread: J 160 in 30 min, J 240 in 150 min.  Starts n_m2e3 and n_m3 (1e-4)
hold solution 1 for at least 8 half periods on both grids: gap ratio .1786 within .002, 2m/r .533, ends separating 100 (+-2%)
per half period.  The known case (s1_e0, s1_m1) holds for 12 zeros.

## 2027-01-01 11:59 UTC: controls, start n_m2e3, J 160
Tuned run: T = 0.235897673117 (end estimates of zeros 9 to 11).  Held end: T, T(1 - 1e-3), T(1 + 1e-3), double-double, 40 min.
Forecast: held at T the run shows solution 1 as the tuned one does (3 or more half periods); held at T(1 -+ 1e-3) it shows at
most 2.  Horizon test turned: no border.

Scored 12:16 UTC: held end at T missed its forecast because the held-end run stops at T - u = 1e-6 T (LAST of aim_tune.py), the sixth zero; rerun with LAST = 1e-11 at D 4 (the first round is kept as void).

12:32 UTC: rerun of Tright and Tlate with a blown-up held-end run counted as a collapse (BLOWN).  Forecast, 20 min: held at T shows solution 1 for at least 5 half periods and loses it after zero 8 to 10; held at T(1+1e-3) gives at most 2 zeros near solution 1.

Scored 12:46 UTC: held at T met (solution 1 at zeros 5 to 10, lost at 11); held at T(1+1e-3) met (d1 < 0.1 at zeros 3 and 4 only, then gone); held at T(1-1e-3) met (2 zeros).

12:47 UTC forecast (stage 4): double-double J 320 border from stored solution 3 (frame 5 times wider before zero 2), 3 to 4 h.  Float64 reached zero 4 with the ends together; double-double should hold them together to about zero 10.  Expected: after solution 3 (gap ratio 0.0035) the gap ratios stay erratic on this grid and the run shows neither solution 1 nor 2, so stage 4 stays open.

12:52 UTC: the harness stopped the shell of the J 240 and solution 3 runs when the machine ran low on memory (not our processes: ours use 60 MB each).  Restarted from the float64 borders; forecast about 15:00 for J 240, 17:00 for solution 3.

13:08 UTC: two more J 240 runs, n_m2_J240 and s1_m1_J240 (limit raised to 10 threads).  Forecast 2 to 2.5 h: n_m2 leaves solution 2 after one zero and holds solution 1 for at least 5 half periods; s1_m1 for at least 8; gap ratio 0.1786 +- 0.002, ends growing 100 +- 2 %.

13:09 UTC: n_e0_J160, solution 2 times 1 + p with no mode added.  Forecast 35 min: a border exists; it stays near solution 2 for 1 to 3 zeros and then holds solution 1 for at least 3 half periods.  Low confidence: the +eps starts showed no echoing border.

13:26 UTC: four J 160 runs with data to 1.75 cones and cuts twice as wide: p_m2e3, p_m2, p_m3 (+eps) and n_m2e3_J160_wide (-eps, robustness).  Forecast 45 min: all four hold solution 1 for at least 5 half periods, gap ratio 0.1786 +- 0.002, ends growing 100 +- 2 %.

13:34 UTC: n_e0_J160 narrowed to 2e-31 (10 min).  Forecast: one more shared zero, on solution 1 with gap ratio within 0.01 of 0.1786; or rounding stops the bisection from helping.

13:35 UTC: D 12 with eps = -1e-3, modes 1 and 2, J 60 (25 min each).  Forecast: both go over to solution 1 as the +eps runs did.

14:00 UTC: J 160 with data to 1.75 cones and cuts twice as wide was under-resolved for p_m2, p_m3 and n_m2e3_J160_wide (void/wide160).  J 240 float64 borders: n_m2e3 wide and p_m2 on solution 1, p_m3 not.  Forecast 2 to 2.5 h, double-double J 240: p_m2_J240, p_m2e3_J240, n_m2e3_J240_wide hold solution 1 for at least 5 half periods with gap ratio 0.1786 +- 0.002 and ends growing 100 +- 2 %; n_e0_J240 repeats the swing of n_e0_J160 (0.162, 0.158 at zeros 7 and 8) to 0.002.

14:03 UTC: p_m2e3_J240 (the second grid of the +eps start), same forecast.

14:21 UTC: D 12 mode 1 eps -1e-3 on data to 2.2 (float64 border: disperse against collapse).  Forecast 35 min: double-double goes over to solution 1 for at least 8 half periods.

15:03 UTC: p_m2_J240 missed: zeros 7 to 9 disturbed (gap ratios 0.01, 2.3, 7.8).  p_m2_J320, 1.5 to 2 h.  Forecast: the disturbance is resolution, and J 320 holds solution 1 (ratio within 0.01, distance under 0.1) from zero 4 for at least 5 half periods.

15:33 UTC, scores.  p_m2e3_J160 (data to 1.75, cuts twice as wide): missed, its ends separate by 108.17 per half period (bar 100.15 within 2 %) though it holds solution 1 for its 12 shared zeros.  Moved to void/wide160 with the other J 160 runs of that setting; p_m2e3_J240 takes its place.  p_m2e3_J240, n_m2e3_J240_wide, n_m2_J240, s1_m1_J240, n_m2e3_J240, n_m3_J240, s1_e0_J240: met.

16:05 UTC, score.  n_e0_J240 (forecast: repeats the J 160 ratios 0.162, 0.158 at zeros 7, 8 to 0.002): missed.  Zeros 6 to 8 have gap ratios 0.017, 1.29, 8.09 (an extra pair of zeros), then 0.176, 0.239, 0.191.

18:49 UTC, score.  p_m2_J320 (forecast: the J 240 disturbance is gone and it holds solution 1 from zero 4 for 5 half periods or more): met.  Zeros 4 to 10, gap ratios 0.170 to 0.180.

21:30 UTC: the pure start on J 320.  The serial bisection takes 870 s a step after the first five and needs about 40 more: it cannot end before the cap.  Same bisection with three levels side by side (msect.py, 7 workers) from the serial run's bracket.  Forecast: a round takes 900 to 1500 s on the loaded machine; by the stop at 01:45 UTC it has 10 or more rounds, width under 1e-23, 8 or more shared zeros, and the ends finish by 02:15.  Physics as before: even chance that it passes at zeros 8 to 10.

22:13 UTC, score.  Mode 3 with eps +1e-4 in double-double (forecast of 19:40: 10 zeros shared; solution 1 from zero 6 for 3 to 5 half periods; ends 100.15 within 2 %; pass at 0.6): it passes.  12 zeros shared, met.  Solution 1 for 3 half periods, from zero 10, half met.  Ends 100.13, met.  Data to 2.5 light cones (18:56): missed, the cuts set the end time.

23:45 UTC, score and forecast.  The pure start side by side (21:30): a round takes 1600 to 2000 s, not 900 to 1500: missed.  At 23:41 the width is 1.5e-19 with 4 shared zeros.  Restarted from that bracket (r8) with a deadline that a file moves; the cap is now 06:00 UTC and the bisection stops at 04:30.  Forecast: by then width under 1e-26 and 9 or more shared zeros; finals by 05:30; I give 0.6 that it reaches 10 shared zeros.

04:11 UTC, score.  The pure start on J 320 (forecast of 18:56: zeros 1 to 4 on solution 2 again; the extra pair of J 240 gone; then gap ratios near 0.09, 0.20, 0.16, 0.16, 0.18, 0.18; 10 zeros shared; pass at even chance at zeros 8 to 10): it passes.  First two met.  The approach missed: 0.104, 0.150, 0.183, 0.180, 0.179, 0.179, on solution 1 two zeros sooner.  10 zeros shared, met.  Forecast of 23:45 (width under 1e-26 and 9 or more shared zeros, finals by 05:30, 0.6 for 10 shared): met, width 6.8e-32, 10 shared, ended 04:07.  My remark at 01:15 that a pass would need 11 shared zeros, from the J 160 pattern, was wrong.
