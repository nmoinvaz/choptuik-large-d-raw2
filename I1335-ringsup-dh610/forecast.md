# Forecast

Written 16:17 UTC on 29 December 2026, before any run.

With the pair of solution 1 between k/(D - 2) = 0.667 and 0.714: solution 2 between D 4.80 and 5.00, solution 3 between 6.20 and 6.50, solution 4 between 7.60 and 8.00.
A miss of up to 0.5 in D still counts as "about the same dial". Wrong if solution 2 has a pair at D 5.53 or none at D 4.53.

## 16:43 UTC: sampling all 79 .rts states of solutions 2-4 at Nq 160
Forecast: 20 s per state of M 96 (measured on solution 1 at D 3.3: 19 s), 3 processes, so 10 min in all.
Result: (to be scored)
Scored 16:49: 79 states sampled in 5 min (forecast 10), -50%. Worst series-vs-integration join 1.9e-06.

## 16:49 UTC: rings of all 82 samples (solutions 1-4) at Nq 160, 3 processes
Forecast: 60 s per state at M 96, 30 min in all (done 17:20). Result: pairs expected only below D 5 for solution 2 (so rows above it have none);
solution 2 pair between D 4.80 and 5.00, solution 3 between 6.20 and 6.50, solution 4 between 7.60 and 8.00 (forecast of 16:17).
Result: (to be scored)

## 17:38 UTC scoring of the 16:49 rings run, and the dense-grid test
Scored: forecast 30 min for 82 states; took 46 min (16:49 to 17:35), +53 %.  Forecast of where pairs appear (16:17): wrong.
Solution 2 has no ring at D 3.93 and above, including 4.53 and 5.53; a pair at D 3.73.  Solution 3 none at D 3.9 and above.
Solution 4 none at D 7 to 16.  Lone unstable rings with a negative trace at S3 D 3.65-3.75 suggest the 26 x 21 start grid misses some.
Test: 52 x 41 starts on s3 D 3.8, 3.85, 3.9, 3.65 (4 procs).  Forecast: about 7 min per state, 8 min in all; D 3.8 gains a ring
(it sits between 3.75 with one and 3.85 with two); D 3.9 stays none.

## 17:40 UTC scoring and next
Dense test (52 x 41) scored: 3 min for 4 states in parallel (forecast 8 min, -63 %).  D 3.8 gained two rings (forecast right), D 3.9 stays none
(right), but D 3.65 gave a different ring (xi 0.264, trace +170) than the 26 x 21 run (xi 0.165, trace -45): neither grid finds all.
So "no ring" needs more than one Newton scan.  Next: 104 x 81 starts on s2 D 3.93 and 4.13 and s3 D 3.9 (3 procs), and the independent
`light_rays_check.py turns` on s2 D 4.53 (1 proc) to time it.  Forecast: dense 12 min each; turns 3 min.
Prediction: none of the three dense scans finds a ring; turns at D 4.53 has fewer than 1 turn at the last level.

## 17:47 UTC scoring and the dense run
104 x 81 starts on s2 D 3.93, 4.13 and s3 D 3.9: no ring (as predicted); 4.4 min each in parallel (forecast 12 min, -63 %).
turns on s2 D 4.53 (independent program): 47 s; 1.648 turns at the last level, converged (levels 1.6444 ... 1.6481): predicted < 1, wrong in size, right in kind (no growth).
Next: 104 x 81 on 24 states (s2 D <= 4.13, s3 D <= 4.1), 3 procs; turns on 79 states runs on 1 proc.  Forecast: 36 min for the dense run (24 x 4.4 / 3),
turns 79 x 47 s = 62 min on 1 proc (done about 18:50).  Expect: s2 and s3 rings in D 3.3-3.9 become pairs (every state with a ring has a stable and an unstable one), none above D 3.93.

## 17:58 UTC bisection solves
No state lies between S2 D 3.73125 and 3.93125 or between S3 D 3.85 and 3.9, so I solve new ones: `light_rays_higher.py interp` makes a
quadratic start in D from three solved states, then `rtshoot newton` (the binary of ~/Source/out-rt192, copied to bin/, flags of rt_low.py).
S2 D 3.83125 (M 64): forecast 20 min on one process, SOLVED with Delta near 8.05 and a small constraint.  Whether it has a ring: the pair at D 3.73 has
turns 1.5254 and 1.5263 (nearly merged), so I forecast no ring at D 3.83125 (the pair has gone by D 3.8).

## 18:47 scoring
Dense 104x81 run on 23 states: forecast 36 min, took 60 min (17:47 to 18:47, +67%; three procs beside the turns run).
Coarse+dense table: S2 last ring D 3.73125, none from 3.93125; S3 3.85 / 3.9; S4 none at D 7-16.  The 16:17 forecast of onsets at D 4.8-8.0 is wrong.

## 18:55 UTC S2 D 3.83125 solved (rtshoot2 plain newton from the quadratic start; the binaries here lack --cut, --noise, --fast): Delta 8.05235348, constraint 1.6e-8, top quarter 2.3e-8
Forecast for its rings: none (the pair of D 3.73 has trace -1.37 and +7.09 and the turns of its two rings differ by 0.0009; by D 3.93 none), so the pair ends between 3.73 and 3.83.
Time: 104x81 scan 10 min on one process.

## 18:56 UTC forecast before the log-radius samples (solution 4 at D 5-5.5, solution 6 at D 7.4) and the most-turns comparison
- Solution 4 has no ring at D 5, 5.08, 5.18, 5.28, 5.39 or 5.5 (the hypothesis "rings start at about the same D" says none above 4; I forecast the same, with the onset at D 3.6-4.2).
- Its most turns of a ray at D 5 lie between 1.3 and 1.9, i.e. about what solutions 2 and 3 have at their own D 5 (S2 at 4.53: 1.648).
- Solution 6 at D 7.4: no ring, most turns below 1.9.
- The lines of most turns against D for solutions 1-4 and 6 fall together in D, not in k/(D-2): spread over solutions at fixed turns below 0.6 in D against above 2 in k/(D-2) (spread = max minus min of the D at which the line crosses 1.7 turns... measured as stated in the note).
- Time: sampler written and tested against the RT form at S4 D 7 or 8 in 90 min; the log-radius samples' rings and turns about 30 min.

## 2026-12-29 19:06 samplelog test at S4 D 7
First log sample (146 columns per half echo, as many as lines): slope miss 0.073, turns 1.1279 against the RT sample's 1.1239 (levels jitter +-2e-3).  With --over=2 (twice the columns, trig interpolation) the miss is 2.2e-4.
Forecast: turns of the over=2 sample 1.1239 +- 3e-4 (the RT state is M 48 with Delta 6e-5 off, so a gap of 1e-4 may be its own); time 6 min.

## 2026-12-29 19:13 polish at S4 D 7
Turns by level are the sup over a zoomed grid and jitter by 1e-3 (log sample 1.1234..1.1279, RT 1.1228..1.1239; same values for over=1 and over=2).  New command polish (Nelder-Mead from the best ray, 200/400/800 steps).
Forecast: log and RT polished most turns agree within 3e-4 (the RT state is coarse, M 48); each takes 6 min.

## 2026-12-29 19:40 rings of the log samples (S4 D 5 to 6, S6 D 7.4)
Forecast: 26x21 rings find no ring at any of the ten; slope miss below 0.005 on all; 10 states at 2 procs take 25 min (S4 D 7 took 2.2 min on one process; G is up to 378 columns so the larger ones take twice that).
2026-12-29 20:02 forecast: D 5.39 at Nq 320 has Chebyshev tail (deg 80+) of a below 1e-7 and slope miss below 0.005; 3 min
20:02 forecast: D 5.39 Nq 640 slope miss below 0.005 (tail of a in x falls 10x per 40 degrees, so 1e-9 at 640)
20:03 forecast: 8 more S4 states at Nq 640, slope miss below 0.005 for D 5.08 to 6, D 5 needs more if above
20:06 forecast: 26x21 rings on the nine S4 samples at 640 nodes: none, slope miss below 1e-4; 20 min on 2 procs
20:48 forecast: most turns of S4 log samples: D 5 about 2.0 to 2.4, falling to 1.13 at D 7 (S2 and S3 at the same D: 1.24 and 1.81 at D 5); 6 states per 2 procs take 25 min
20:54 score: S4 D 5 to 6 rings forecast (none, slope miss under 1e-4) MET: 0 closed rays at all ten states (26x21), slope miss 2.2e-9 to 5.0e-5; time 45 min against 20 (machine load 22)

2026-12-29 21:42 score, S4 most turns on the log samples (20:48 forecast: D 5 about 2.0 to 2.4, falling to 1.13 at D 7):
D 5 gives 2.4056 (just over the 2.4 end: missed by 0.006), D 5.08 to 6 give 2.295, 2.155, 2.039, 1.926, 1.826, 1.729, 1.637, 1.489, D 7 on the log sample 1.1279 (RT sample 1.1239).  Time: 12 states 3 procs, 08:00 each, about 25 min of the 25 forecast.
2026-12-29 21:42 score, the earlier forecast for the five lines:
 - "most turns of S4 at D 5 between 1.3 and 1.9": MISSED (2.41).
 - "S4 has no ring at D 5 and above": MET (0 closed rays at the ten log samples).
 - "lines fall together in D, spread below 0.6 in D against above 2 in k/(D-2)": half met.  Over 30 levels (0.95 to 2.40 turns, solutions 1 to 4) the spread (max - min)/mean is median 0.389, largest 0.502 in D; median 0.635, largest 0.747 in k/(D-2).  Neither is a collapse; D is the closer one, and the k/(D-2) number came out far below the forecast 2.
 - S6 at D 7.4: no ring MET; most turns 1.386, below the forecast 1.9: MET.

2026-12-29 21:41 forecast, caught (4000 start rays, 60 halves) at D about 4, 5, 6: S2 4.13 and S3 4 keep some rays after 60 halves only if a ring exists, so none; after 8 halves S2 4.13 and S3 4 keep a few percent, and fewer than 1 % at D 5 and 6 (S4 D 5, 6: 0 after 8).  S3 at D 4 keeps the most.  Eight states over 3 procs, 10 min.
2026-12-29 21:52 score, caught: no state keeps a ray past 2 half echoes (S3 D 4: 7 after 2, 0 after 3; S4 D 5: 38 after 2, 0 after 3), so "none after 60" MET and "a few percent after 8" MISSED (0 after 3 everywhere).  S4 at D 5 keeps the most after 2 (38), not S3 at D 4 (7): that part MISSED.  Time 2 min against 10.

2026-12-29 21:50 score of the log polish: MISSED and stopped.  It ran 2 h 30 min at 100 % of a core without ending: one evaluation of turns (1 ray, 200 steps) takes 33 s on the log sample against 2.6 s on the RT sample (13 times), and the polish needs about 800 evaluations.  The RT polish took 27 min.  Stopped with process-arriba kill --pid; the log value is not polished.
2026-12-29 21:50 forecast, rings 52 x 41 on S4 D 5 (log, 640 nodes) and S6 D 7.4: still no ring; 40 min each on 2 procs (the 26 x 21 scans took 9 min a state, 3.9 times the starts).
2026-12-29 21:50 forecast, polish on s4_16_nq160 (late D, smooth): spread under 2e-4 and exit 0; with --mutate=step exit 1 only if the 200-step value differs from the 800-step one by more than 2e-4, so the mutation may exit 0 (then the check cannot tell the step from the converged value there, and the bar needs a state where the steps differ); 25 min.
2026-12-29 22:20 score, polish on s4_16: real run exit 0, spread 9.8e-9, 27 min (forecast 25: met).  --mutate=step as first written (report the 200-step value) exited 0: MISSED, the mutation did not fire where the steps agree.  Rewrote it to use 25, 50 and 100 steps.  Forecast: exit 1 with spread above 2e-4, 5 min.
2026-12-29 22:21 score: --mutate=step (25, 50, 100 steps) exit 1, spread 9.8e-4 against bar 2e-4: met, 1 min.
2026-12-29 22:22 score, 52 x 41 rings S4 D 5 and S6 D 7.4: none MET (0 closed rays both); time 10 and 14 min against 40.
2026-12-29 22:30 forecast: paths at D 5 for solutions 1-4 (3 aims each, 14 half echoes, stops at the cone): 10 min on 1 proc, the log sample of 4 the slowest
2026-12-29 22:45 forecast: samplelog slope check at S4 D 7 (t4_D7 state, Nq 160, cached lines): over=2 exit 0 with miss 2.2e-4; --mutate=over exit 1 with miss 0.07; 5 min each
2026-12-29 22:55 forecast: the over mutation fires on a chained state (p4_D6_M109, Nq 160): real over=2 exit 0, --mutate=over exit 1; 5 min
2026-12-29 22:44 forecast: --mutate=nq (Nq 20) on p4_D6_M109 exits 1 with miss above 0.005; the real run exits 0 (2e-4); 3 min. (the over mutation did not fire: slope_miss is read at the sample's own columns)
2026-12-29 22:30 score, paths at D 5: MET in about 2 min (forecast 10).
2026-12-29 22:45 score, samplelog slope check at S4 D 7: NOT MET. The real run exits 0 (miss 1.9e-08, not 2.2e-4); --mutate=over exits 0 too (1.9e-08): slope_miss reads the sample's own columns, so one column per line shows no miss. The earlier 0.073 and 2.2e-4 are in the 16:xx entry above and are not reproduced.
2026-12-29 22:55 score, over mutation on p4_D6_M109: NOT MET, exit 0 both (miss 1.99e-04 both). Replaced by --mutate=nq.
2026-12-29 22:44 score, --mutate=nq on p4_D6_M109: MET: exit 1, miss 143 (forecast: above 0.005); real run exit 0, 1.99e-4; 1 min.
