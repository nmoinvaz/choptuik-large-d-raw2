# flow check: forecasts, each written before its run

## Stage 1, known cases (written 2026-12-31 22:41 UTC)
Time: each of the three solves under 10 min on one core; solution 4 at D 4 the longest.
Result: h within 1e-6 of solution 3: 5.662486, solution 4: 7.505759549, solution 2: 3.848154372.

Score of stage 1 (old settings, 22:50 UTC): stopped before the end on an instruction to drop the ridge setting; no result.

## Pilot of the full-step Newton (written 2026-12-31 22:50 UTC)
Solutions 2, 3, 4 at D 4, 20 points, rtol 1e-12, start h x 1.001, pieces max(12, ceil(h/0.33)).
Time: 3 min, 6 min, 20 min. Result: 2 and 3 return to 3.848154 and 5.662486 within 1e-6; 4 does not converge or returns elsewhere.

## Stage 2, moved starts, solutions 2 and 3 (written 2026-12-31 22:56 UTC)
40 solves, 7 processes beside the solution 4 pilot. Time: 40 min. Result: every start (h x 1.001, x 0.999, bump, kept) and every
change of N, rtol and pieces returns h within 1e-6 of the value of the other solves of the same state.

Score of stage 2, uncapped steps (s2b, stopped 23:14 UTC to add the step cap): solution 2 at D 4 came back from every
converging start and change within 2.3e-10; solution 3 at D 4 within 2.4e-6 (forecast 1e-6 of h, met: h is 5.66); solution 3
at D 5 did not (2.9e-4 across grids): the forecast failed there. The 1% bump of max |H| diverged on all three.

## Step cap pilot (written 2026-12-31 23:14 UTC)
s3 D 5 (13 pieces, 20 points, up and kept) and s2 D 4 up, step x radius <= 5. Time: 6 min. Result: s3 D 5 residual falls
below 1e-9 and stays, up and kept agree within 5e-6; s2 D 4 unchanged within 1e-9.
Score of the step cap pilot (23:18 UTC): s2 D 4 unchanged (met). s3 D 5 did not reach a floor below 1e-9 and up and
kept differ by 9e-5 (failed): h moves by up to 1e12 per unit of residual there.

## Stage 2 with the cap, folder s2c (written 2026-12-31 23:18 UTC)
Solutions 2 and 3, 11 starts and changes each at two D, 8 processes. Time: 20 min. Result: solution 2 at D 4 within 1e-9
everywhere it converges; solution 3 at D 4 within 3e-6; solution 3 at D 5 scatters by about 1e-4; the additive bump diverges,
the 1% factor converges.
Score of stage 2 with the cap (23:41 UTC): solution 2 at D 4 within 5.6e-10 (met); solution 3 at D 4 within 2.9e-6
(met); solution 3 at D 5 scatters by 4e-4 (scatter met, 1e-4 guessed); the additive bump diverged at D 4 but converged for
solution 2 at D 5.03125 (partly wrong); the 1% factor diverged for solution 3 and converged for solution 2 (partly wrong).

## Build of the double-double program (written 2026-12-31 23:41 UTC)
cargo build --release -j 2 of solver/newmath/flow_period at origin/wip/i1326-flow5 4035fd768. Time: 5 min. Result: builds.
Score of the build (23:43 UTC): built in 1.6 min (met).

## Double-double pilot (written 2026-12-31 23:43 UTC)
Solutions 2, 3, 4 at D 4, 20 pieces, one thread each, default grid and rtol, h pushed by +0.1% (dh). Time: 3, 10 and 20 min.
Result: all three converge; 2 and 3 give the stored h within 1e-6; 4 returns h 7.505759 within 1e-5 (less sure).

## Controls (written 2026-12-31 23:46 UTC)
Solution 3's state at D 4 against solution 4's row, and solutions 2 and 3 solved at D 4.001 against the rows at D 4.
Time: 6 min. Result: all three solve and are reported as different.
Score of the controls (23:52 UTC): all three solve and are reported as different (met, 5.6 min).
Score of the double-double pilot so far: solutions 2 and 3 at D 4 give the stored periods within 1.6e-12 and 1.6e-11 in 160 and
263 s (met, faster than forecast).

## Stage 3 in float64, solutions 1 to 3, folder all1 (written 2026-12-31 23:52 UTC)
73 states, three solves each, 7 processes. Time: 2 h (cut by failures at high D). Result: solution 2 counts in most rows;
solution 3 counts near D 3.2 to 4.3 and fails from about D 4.7 up.
Score of the double-double pilot (23:56 UTC): solution 4 at D 4 solves in 718 s and gives the stored period within 3.4e-11
(met; better than forecast).

## Test of the double-double queue (written 2026-12-31 23:56 UTC)
--only=1 (solution 1 at D 4, three solves), one slot. Time: 6 min. Result: the three agree within 1e-9 of h.

Score of stage 3 in float64 so far (00:05 UTC): stopped for solution 3: one Newton step at D 3.2 takes about 8 min (up to 476
points), which the 12 h cap does not allow for 44 states. The forecast of 2 h was wrong.

## Stage 3, rearranged (written 2027-01-01 00:05 UTC)
Float64 for solutions 1 and 2, folder all1, 3 processes: 90 min; solution 2 counts in nearly every row within 1e-8 of h.
Double-double for solutions 4 and 5, folder ddA, 5 processes: 5 h; most rows count, with h within 1e-9 of the stored one.

## Double-double queue with commit cd4628ad0, folder ddB, solutions 4 and 5, 5 processes (written 2027-01-01 00:08 UTC)
Time: 4 h. Result: most rows count, h within 1e-9 of the stored one where the stored error allows; ddA is void (stopped for
the newer program before any solve finished).

## Double-double queue for solutions 1 to 3, folder dd23, 3 processes (written 2027-01-01 01:23 UTC)
73 states, 3 solves each. Time: 4 h. Result: nearly all solutions 1 and 2 count and agree with the stored periods within
the stored error plus 1e-11; solution 3 below D 3.4 may need starts from a nearby D.

Score of folders ddB and dd23 (stopped 02:11 UTC): starts from stored states fail below about D 3.5 for
solutions 3 and 4 and often for solution 5. Both forecasts missed.

## Double-double queue outward in D, folder dd3, 8 processes (written 2027-01-01 02:11 UTC)
119 states, 3 solves each, starts from the nearest solved D. Time: 4 h. Result: solutions 1 to 4 count in nearly every
row and agree with the stored periods within the stored error plus 1e-11.

## Walk in small steps for the open states, folder dd3 (written 2027-01-01 05:48 UTC)
dd3 at this time: solutions 2, 3, 4, 5 count 21 of 28, 27 of 44, 21 of 34, 11 of 12; jumps of 0.2 to 0.4 in D below 3.8 crawl.
Time: stop by 08:30 UTC at the latest. Result: solution 2 counts in all 28 rows; solution 3 reaches D 3.35 or lower;
solution 4 reaches about D 3.5 and no lower; solution 4 at D 6.5 to 7.5 and solution 5 at 7.5 count.

## Open states from their own stored states, folder dd3 (written 2027-01-01 06:24 UTC)
Score of the walk so far: solution 4 at D 6.5 counts and D 7 is reached; solution 2 at 3.53 counts; the walk stops below D 3.8
for solutions 3 and 4 (a neighbor 0.02 away starts at residual 0.6). Probe: the stored state of solution 3 at D 3.7 starts with
its points within 6e-7 and takes a full step.
Time: 100 min, 8 processes. Result: solution 3 counts down to D 3.55 or lower, solution 4 to D 3.6 or lower.

## H changed by 1 % in double-double, folder bump (written 2027-01-01 09:13 UTC)
Solutions 2, 3, 4 at D 4 and 5 (solution 2 at 5.03125), a 1 % bump and a 1 % factor, 12 solves, 8 processes.
Time: 25 min. Result: all that converge give the h of the unchanged solves within 1e-10; at least 10 of 12 converge.

## H changed by 0.1 % in double-double, folder bump, kind small (written 2027-01-01 09:27 UTC)
Six solves (solutions 2, 3, 4 at D 4 and 5), beside the three 1 % solves still running.
Time: 20 min. Result: at least 4 of 6 converge, to the h of the unchanged solves within 1e-10.

## Scores written 2027-01-01 09:29 UTC
dd3 (forecast 02:11): missed in part. Solution 2 counts 27 of 28 and solution 3 41 of 44 (nearly every row, met), solution 4
25 of 34 (missed); the stored periods are not met by solution 5.
Walk (05:48): solution 2 in all 28 rows, missed (27). Solution 3 to D 3.35 or lower, met with the states' own starts (3.3).
Solution 4 to about 3.5, missed (3.6). Solution 4 at D 6.5 and 7 and solution 5 count, D 7.5 of both does not.
Own stored states (06:24): met, solution 3 to D 3.3 and solution 4 to D 3.6.

Score of both H changes above (09:34 UTC): void. The Gaussian at X = 0.5 reaches the series coefficients about the
cone, which were left unchanged, so the start had a kink there. Folder bump_void.

## H changed in double-double, Gaussian at X 0.3 of width 0.08, folder bump (written 2027-01-01 09:34 UTC)
18 solves: solutions 2, 3, 4 at D 4 and 5, each with a 1 % bump, a 0.1 % bump and a 1 % factor, 10 processes.
Time: 25 min. Result: at least 12 of 18 converge, to the h of the unchanged solves within 1e-10.

Correction (09:36 UTC): the reason given for voiding bump_void does not hold. Unchanged starts have the same series
residual at the first step (3.8e-2 to 2.8e-1, dd3 logs) and converge, so the large series residual was not the bump's. Folder
bump_void is a second set of results, with the Gaussian at X 0.5 of width 0.15, cut off when I stopped it.

Score of the H changes, folder bump (10:09 UTC): 10 of 18 converge (forecast at least 12: missed); those that do give the
h of the unchanged solves within 6.2e-15 (met).
