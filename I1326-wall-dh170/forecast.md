# Forecast, written before any solve longer than 10 minutes (2027-01-01, wall task of #1326)

Written from the walk logs of the midcount task and the source of `flow_period`, not from new runs.

## Which bound, tolerance or precision stops each walk

Forecast: none of the three. The walk stops when Newton's method does not converge from the predicted start:
- the start's residual R0 is in the series rows of the cone (points 1e-5 to 1e-4, series 1e-1 to 4e1),
- the iteration cap (it=10), the damping (max=0.3) or the walker's kill rule ends solves that are falling,
- the state-norm bound (1e6) is not hit, since no failing log has "the start cannot be evolved",
- precision is not hit, since every accepted solve reaches 1e-26 and failed ones stop at 1e-6 to 1e1.

From the logs: R0 = C(D) x |prod (D - D_i)| over the three states of the predictor. With states 0.1 apart, C is
constant (s2 340 from D 19.0 to 19.21, s3 350 to 500 from D 15.4 to 16.24). When the walker shrinks its steps the
three states come within 0.01 of each other and C jumps to 1e5 (s2) and 6e3 (s3): the predictor then amplifies the
states' own errors and R0 stops falling with the step. So the wall of s2 and s3 is the walker's, not the solution's.

## Is k/(D-2) or the growth over a half period one number at the walls?

Forecast: no. With k = 50 for all four, k/(D-2) is 2.96, 3.57, 5.56, 6.78. The fastest rate times the half period gives
growth exp(top h) of 18, 51, 1.1e3, 2.4e4: it falls with D on each solution and differs by three orders between
solutions. The norm of the half-period map (FLOW_WHERE's largest entry of a piece) is measured, not forecast.

## Fixes, one at a time, each with its reason before the run

1. A start from states kept 0.1 apart in D, four or five of them (not the three latest). Reason: the noise of close
   states is what raises C. Forecast: R0 at s2 D 19.0381 falls from 3.4 to about 0.3 x (step/0.0125)^3 ... (below 1).
2. Iteration cap 10 to 30 and the walker's kill rule relaxed. Reason: 19.0381 of s2 and 16.3379 of s3 stopped at the cap
   with residual 1.7e-6 and 6.9e-18, one step from converging.
3. More pieces per half period (pieces=30, 40). Reason: the residual of a piece is the start's error times the
   growth over the piece, exp(top h / S); more pieces shrink it. Forecast: R0 falls by under 2x, since R0 is in the
   series rows that do not grow with the piece length. Small effect.
4. Double-double from the start of the step: already so. The program runs all arithmetic in double-double
   (README of flow_period) and the states keep both parts. Not a change to test; the failing residuals are 26
   orders above the 1e-26 floor.

## Goal: D 20

| solution | from | forecast that the walk reaches D 20 in 8 hours | why |
|---|---|---:|---|
| 2 | 19.03 | 70 % | clean spacing keeps C near 340; R0 needs it above 0.5 x |
| 3 | 16.24 | 45 % | C grows 350 to 530 over 0.8 in D; 3.8 in D to go, 5 to 9 minutes a solve |
| 4 | 11 | 15 % | fails at R0 0.1 to 0.7 with Newton stalling, so a different cause; 9 to 18 minutes a solve |
| 5 | 9.375 | 10 % | the same, and it has 10.6 in D to go |

If a walk does not reach 20, the report says how far it got and what stopped it.

## Fix A, reason written before the run (22:30 UTC)

Fix A is `it=30 max=1.0` on the solve, nothing else changed (same 3-state start, same kill rule, same grids).
Reason: three solves of s2 started from the failed starts (exp1) gave: D 19.105 with it=30, max 0.3 reached the
floor (3e-27) at iteration 13 from R0 of about 30; D 19.21 with max=1.0 reached it at iteration 14, but with max 0.3
it was still at 5.5 after 18 iterations. So the cap of 0.3 on the change per step, not precision and not the bound,
held these starts back; the walks' cap of 10 iterations cut solves one to three iterations short.
Forecast for the walks with fix A (solutions 2, 3, 4 at once, 3 processes; then 5): s2 reaches 20 (75 %), s3 reaches
20 (55 %), s4 passes 11 (60 %), reaching 20 (15 %). The walkers' kill rule may still stop solves that are falling
slowly (residual falls under 20 % over three steps); if a walker stops on it, the next run has KILL=0.

## Probe 1, reasons written before the run (23:55 UTC): the start residual against the states in the start

s3 walks by 0.1 in D from a start of three states with R0 of 5 to 9 (floor in 10 to 13 iterations) and by 0.2 with R0 of
20 to 28 (killed: the line search takes steps of lam 0.05). R0 falls by 3.5x when the step halves, so the predictor
has an error of order 2 in the step, not 3 (a cubic would fall by 8x). Reason to test: the predictor (a polynomial in D
through the states, with the series shifted by the change of ln(T/R)) is limited by something other than the number
of states. Forecast: at a target 0.2 above the last state, N = 1 gives R0 above 100, N = 2 about 40, N = 3 about 22 (as
seen), N = 4 (four states 0.1 apart) within 30 % of N = 3, and four states 0.2 apart about 2x worse than 0.1 apart.
pieces=30 and pieces=40 change R0 by under 2x (R0 sits in the cone series rows).

Probe 1 result, scored (23:58 UTC; out-wall/probe1/{a,b,c30,c40}.csv): forecasts were for N = 2, 3, 4 at a target 0.2 above
the last state: N = 2 about 40 (71), N = 3 about 22 (22.6, right), N = 4 at 0.1 spacing within 30 % of N = 3 (3.7,
6x lower: wrong), four states 0.2 apart about 2x worse than 0.1 apart (10.2 against 3.7, 2.7x: roughly right),
pieces 30 changes R0 by under 2x (10.5 against 22.6, 2.2x lower: wrong by a little). A fourth state and more
pieces both cut R0; N = 1 cannot move D (predict keeps the state's own D; the row is not a probe).
Next, reasons before the run: a fifth state (N = 5) by the same reason as the fourth: the polynomial's error falls with
each state while the states are 0.1 apart; forecast R0 of 0.7 (5x lower than N = 4). N = 4 with pieces=30: forecast 1.8.

Probe 1b scored (00:01 UTC; d.csv, e30.csv, c40.csv): N = 5 at 0.1 spacing gives R0 2.67 (forecast 0.7: wrong; 1.4x
below N = 4, so the fourth state is the knee); N = 4 with pieces=30 gives 3.41 (forecast 1.8: wrong; 8 % below 3.71);
pieces=40 gives 22.6 for N = 3, equal to pieces=20 to three digits (40 is a multiple of 20, so the boundaries of the old
pieces stay and the largest jump stays): the 2.2x drop with pieces=30 at N = 3 is the max norm moving to new
boundaries, not a better start. More pieces do not lower the start's error; a solve at the walls is needed to see
whether they change the iterations (not run yet).
Decision: restart the s3 walker with 4 states and steps of 0.15 (walkB), on the ground of R0 3.7 at 0.2 ahead with 4
states 0.1 apart against 22.6 with 3. Forecast: no kills, 7 to 9 iterations, about 0.15 in D per 9 minutes.

Fix C for s4 and s5 (00:36 UTC), reason before the run: the start residual at step 0.2 has grown with D (s4: R0 8, 12, 18 at
13.6, 13.8, 14.0, 14 to 16 iterations, one kill; s5: 0.7 to 3.7 from 11.08 to 11.88, up to 10 iterations) while the
fourth state cut R0 6x for s3 (Probe 1). Restart both with NSTATES=4, STEP0=0.2, MAXSTEP=0.25 (walkC; same solve keys).
Forecast: s4 iterations fall to 5 to 8, no kill at 0.2, a kill rate under 20 % at 0.25; s4 reaches D 20 by 03:00 UTC
(60 %), s5 by 04:15 UTC (50 %). If a 0.25 step is killed twice, set MAXSTEP back to 0.2.

Fix D (01:25 UTC), reason before the run: the solve logs show step = max / correction norm at the start (s3 18.1363: step
0.153, 0.180, 0.220, 0.282, 0.393, 0.647, 1.0 with max = 1.0 and corrections 6.5, 5.5, 4.5, 3.5, 2.5, 1.5, 0.5): the walk
spends its iterations in steps capped at a change of 1.0 in the correction, and reaches the full Newton step only at
iteration 6. The cap max = 1.0 was picked to get past exp1's stall, not for speed. Test: max = 100 on the start of
s3 18.2863 (R0 6.5; 9 to 11 iterations with max = 1.0) and on the killed start of s4 14.8 (R0 23). Forecast: s3 reaches the
floor in 5 to 7 iterations (70 %); s4 14.8 reaches the floor in under 12 (50 %), else the line-search test stops it.
This test takes the slot of the s4 walker (killed for it, restarted afterward with the better key).

Fix D scored (01:31 UTC; fixD/a.log, fixD/b.log): max = 100 on the s3 18.2863 start reached the floor at iteration 3
(6.98e-27) in 182 s against 9 to 11 iterations and about 390 s with max = 1.0 (forecast 5 to 7: better than forecast).
On the s4 14.8 start (R0 23, killed with max = 1.0 and max = 0.3) it reached 3.1e-26 at iteration 4 in 336 s (forecast
under 12: yes). The cap max is the wall: Newton's full step is taken from the start (step 1.000 at every useful
iteration). Next: all three walkers on SOLVE="it=10 max=100", NSTATES=4, STEP0=0.3, MAXSTEP=0.5 (walkD), forecast:
no kill at 0.3, about 4 iterations each, 3 to 4 minutes per solve; kills at 0.5 possible (40 %); s3 at D 20 by 02:00, s4 by
03:30 (60 %), s5 by 04:30 (50 %).

walkD read at 01:45 UTC: steps of 0.3 solve in 4 to 6 iterations and about 3 minutes (R0 27 to 44, all three floors);
steps of 0.5 fail (R0 87 to 600: iteration cap at s3 19.3863, Newton stopped at s4 15.225 and s5 13.5), and the
walker doubles back to 0.5 after every success, so each second attempt is lost. Forecast missed (40 % kill at 0.5: all
three failed). Restart as walkE with MAXSTEP=0.3 (every other key the same).

seven45 link (01:50 UTC), forecast before the test: notes/FLOW_SEVEN.md walks solution 7 down from a start whose residual
is 1.6e-6, far below what max limits, and stalls at 1.9e-7 on the acceptance test (x2 < 1 - 0.5 lam), which its drop key
relaxes. Here the first stop is max (Fix D), the second clause of the same loop. Test: the drop patch, applied to a
copy of prog2 (prog_drop), on walkD/s4/s4_15.225_G1.txt.pre (R0 225, failed with max = 100, Newton stopped after 8
iterations at 6.9e-11) with max = 100 and drop = 0.9. Forecast: the unpatched run stops at about 1e-10 again (it is
the same start); with drop = 0.9 it reaches the floor (55 %).

Fix E (02:03 UTC), reason before the run: s5 13.15 ended at 6.0e-22 with lam 0.002 (the stagnation of the floor; every
accepted state before ended at 1e-24 to 1e-28) and was refused by the walker's 1e-22 cutoff, costing a solve and a halved
step. The floor rises with D (series growth amplifies rounding), so the walkers take FLOOR=1e-19 from walkF on; a
state accepted at 1e-19 is 1e-19 from a zero of the residual, 8 orders under the 1e-11 changes in the period that the
next predict sees. Forecast: no refused floor solve in walkF at s5 (70 %).

s3 at D 19.76 (02:36 UTC): steps of 0.075, 0.0375 and 0.15 from the state 19.7613 start at R0 2.5e4, 1.3e4, 4.4e4 (the solve
at 0.075 from 19.6863 had R0 224, 19.7613 floor). R0 rises as the step falls, which a polynomial in D cannot do, so the
fault is in the states (or their spacing: 19.1863, 19.4863, 19.6863, 19.7613). Probe: N = 2, 3, 4 from the last states to
19.7988 (walkF/probe, it=1 max=100). Forecast: N = 2 (19.6863, 19.7613) gives R0 under 500 (60 %); if N = 4 stays
above 1e4, the state 19.7613 itself is wrong (its solution is less accurate than its residual says).

Probe at s3 D 19.7988 scored (02:38 UTC, walkF/probe/p.csv): N = 2 R0 6.5e3, N = 3 1.2e4, N = 4 1.3e4. Forecast (N = 2 under
500, 60 %) missed. The period of the state 19.7613 agrees with the stored Delta (wall_period: -4.8e-6 against a spread of
1.4e-4), so the state is right; the start error is in the cone-series rows (points part 4e-4). The three solves that
failed were all killed by the walker's own rule "first residual above 1e3" after one iteration (60 s each), and the
solve from R0 755 ran out of its 10 iterations at 3.75e-18 with lam 1. That rule came from max = 0.3 damping, where a
first residual above 1e3 did not converge; with max = 100 the solves take full steps.
Fix F, reason before the run: turn the R0 kill off (KILL=0) and give the solve it=20, for s3 from the state 19.7613,
steps 0.075 to 0.15, four states. Forecast: the solve from R0 ~ 1e4 reaches 1e-19 within 12 iterations (50 %); s3
reaches D 20 (40 %), because R0 has grown 4x per 0.15 in D since 19.49.

s3 19.8363 from 19.7613 with KILL=0 it=20 max=100 scored (02:50 UTC): R0 2.5e4, 13 iterations all at lam 0.003, the
residual 2.48e4 to 2.38e4; Fix F fails (forecast 50 % reached 1e-19: missed). The full Newton step (size 3e4) gives no
decrease at any lam above 0.003, so the start is outside Newton's region, not short of iterations. The start error is in
the cone series (R0 series 2.5e4, points 1.4e-3). predict builds the series by shifting each state's series on the map
d z^3 (10 - 15 z + 6 z^2) (moved() in main.rs) with z = x/cmin, and cmin = -1.5 is the extent of the shift.
Probe, reason before the run: cmin sets how much of the grid the D shift is spread over; a smaller shift gradient
should leave the series smaller. Forecast: cmin = -3 lowers R0 at 19.7988 (N = 2) by a factor above 3 (40 %).

cmin probe scored (02:53 UTC, walkG/probe/c-3.csv, c-0.75.csv): R0 at 19.7988 N = 2: 6.6e3 (cmin -3), 5.5e3 (-0.75), 6.5e3
(-1.5); N = 4: 1.3e4, 1.0e4, 1.3e4. The forecast (factor above 3) missed: cmin is not the cause. series_dep.py: on piece 7
the cone series coefficients reach 75 at j = 49 and a line in D through two earlier states misses the third by 50 % (piece
0: 40 %, coefficient 6e-7). The series of a piece is large where the orbit is near the cone's edge and depends on D far
faster than a polynomial through states 0.2 apart follows.
Probe, reason before the run: more pieces make each piece's series shorter in clock time, so the same D shift is spread
over smaller series; the 30 vs 20 pieces probe at D 17.1 gave 2.2x. Forecast at D 19.7988, N = 4: pieces=30 gives R0
between 3e3 and 1e4 (60 %), under 1e3 (10 %).

pieces probe scored (02:56 UTC, walkG/probe/p30.csv, p35.csv): R0 at 19.7988, N = 4: pieces=30 1.3e4, pieces=35 4.4e3 (20
pieces: 1.3e4). Forecast (3e3 to 1e4, 60 %) held for 35 and missed for 30 (1.3e4, just above). More pieces do not cure the
start: s3 stops where R0 is 1e4 and more, and a factor 3 in R0 buys about 0.05 in D (R0 grew 4x from 19.6863 to 19.7613).

seven45 test start (03:00 UTC): prog_drop built (build.log rc 0); run walkD/s4/s4_15.225_G1.txt.pre (R0 225, stopped at 6.9e-11
after 8 iterations with max=100) with max=100 it=14 drop=0.9. Forecast as written above: reaches the floor (55 %).

seven45 test scored (03:22 UTC): the reference solve of walkD/s4/s4_15.225 did not stall: it reaches 2.44e-23 at iteration 8
(the earlier note that it stopped at 6.9e-11 read the residual before the last step), and the patched run's iterations 0 and 1
were identical to it, so the test could not discriminate; stopped after two iterations (prog_drop solves ran about 10 min
per iteration, against 1 min for prog2: built without target-cpu=native in its build environment; not a fault of the patch).
The forecast premise (an unpatched stall) was wrong.
The clause is different from our s3 stall. seven45's drop accepts a damped step by the fall of the residual (n2 drop < n0)
where the correction ratio x2 stays large. Our s3 19.8363 solve sits at lam 0.003 (eight halvings) with the residual
falling 0.4 % per step. Test, reason before the run: FLOW_WHERE=1 prints n2 and x2 at each lam; if n2 > n0 at every lam
above 0.01, the stall is a nonlinear increase and drop cannot help; if n2 < n0 with x2 >= 1 - lam/2 at larger lam, it is
seven45's. Forecast: n2 above n0 for lam >= 0.02 (70 %).

FLOW_WHERE read (03:24 UTC, seven/where_s3_19.8363.log): the line search tried ONE lam, 0.0032 = max / correction norm
= 100 / 3.14e4, so it never tried a larger step: the stall at s3 19.8363 is the max cap again (max=100 against a correction
of 3e4), not the acceptance clause. The forecast (n2 above n0 for lam >= 0.02) was not testable; seven45's clause is not
involved here.
Fix G, reason before the run: the correction is mostly in the series coefficients (the series rows are linear in them), so a
step of 3e4 is not a nonlinear jump; max=1e6 lets lam reach 1. Test: s3 19.8363 start, it=12 max=1e6. Forecast: reaches
1e-19 within 12 iterations (60 %).

Fix G scored (03:29 UTC, seven/g_s3_19.8363.log): max=1e6 takes lam 0.5, 0.25, 0.03, 0.002; the residual goes 2.5e4 to 6.4e3 and
stops, corrections growing from 3e4 to 4e5: NOT SOLVED after 4 iterations. Forecast (1e-19 within 12 iterations, 60 %)
missed. The start at 19.8363 is outside Newton's basin, whatever the cap. So the stall of s3 at 19.76 is the start, and
the start error is linear in the step (R0 2.5e4 at 0.075 and 1.3e4 at 0.0375 from 19.7613), which is the mark of a slope
wrong at the last state, set by the spacing of the states (0.3, 0.2, 0.075 there).
Fix H, reason before the run: walk s3 again from 19.1863 (states 18.4363 18.5863 18.8863 19.1863) in uniform steps
of 0.05 (STEP0 = MAXSTEP = 0.05, NSTATES 4), so that the four states of each start sit 0.05 apart after three solves. R0 at step
0.05 and spacing 0.05 should be near 406 x (0.05/0.2)^2 = 25 or less. Forecast: reaches 19.8363 by 04:30 UTC (50 %) and
20 by 05:00 UTC (35 %); R0 above 1e3 before 19.8 stops it (40 %).

Fix H scored (04:00 UTC, walkH/s3): 0.05 steps from 19.1863 gave R0 7, 2.6, 7.5, 55, 378 at 19.2363 to 19.4363, each solved
at the floor in 3 to 7 iterations; at 19.4613 R0 2.3e3 (step 0.025) and 19.4488 R0 766 (step 0.0125, stopped at 1.4e-3
after 9 iterations, lam 1). Forecast (19.8363 by 04:30) missed: R0 does not fall with the step and grows about 7x
per 0.05 of D, so small uniform steps reach less (19.44) than the wide-step walk of walkF (19.76, states 0.075 to 0.3 apart).
The start residual is a property of the state's D, not of the step: the wall for s3 is near 19.45 to 19.8, where R0 passes
the 1e3 the solves can take. Not solved: s3 at D 20.

Fix I (04:00 UTC), reason before the run: s4 solves at 19.125 ended at the 10-iteration cap at 1.6e-11 and at 18.975 stopped at
3.5e-8 (walkF, it=10): they were converging (residual falling 1e3 per iteration). it=20 lets them finish. Restart s4 from its
solved states with SOLVE it=20 max=100, steps 0.15 to 0.3. Forecast: s4 reaches 19.5 by 05:00 UTC (50 %), 20 (15 %).

Fix J (04:27 UTC), reasons written before the run:
 s5: the 16.8 solve of walkF ended at the 10-iteration cap at 1.8e-10 after falling about 1e3 per iteration (same as s4 at 19.125).
 Restart s5 from its solved states with it=20 max=100 (walkI/s5). Forecast: s5 reaches 18 by 05:00 UTC (40 %), 20 (5 %).
 s3: the pieces probe at D 19.7988 gave R0 1.3e4 (20 pieces) and 4.4e3 (35 pieces), and 40 pieces did nothing more; more pieces
 cut the start's series error 3x. Walk s3 from the walkF states (top 19.7613) with pieces=35 it=20 max=100, KILL=0,
 steps 0.05 to 0.1. Forecast: reaches 19.85 (25 %), 20 (5 %); the basin edge stays near R0 5e3, so it fails at the first step (60 %).

Fix J scored (04:55 UTC). s5: see the final table. s3 with pieces=35 it=20 KILL=0 from 19.7613: 19.8113 (step 0.05) R0 6.2e3, 20 iterations ended at 4.7e3
(last lam 0.016); 19.7863 (step 0.025) R0 3.2e3, 19 iterations ended at 1.6e3 (newton stopped). Forecast (reaches 19.85: 25 %) missed,
first-step failure (60 %) came true. R0 fell from 6.2e3 to 3.2e3 when the step went from 0.05 to 0.025, about linear in the step; no 20-piece start at
the same D was run, so the gain of pieces=35 over 20 (probe at 19.7988: 4.4e3 against 1.3e4) is not confirmed by this walk. s3 stops at 19.7613 in this program.

Final scores (05:15 UTC).
Fix I (s4 it=20 max=100 from 18.825): reached 19.725 (19.5 by 05:00: yes, at 04:54 19.65 was solved; 20: 15 %, missed). 19.8 (step 0.075, R0 370) ended at 0.21 with
lam 1 (newton stopped); 19.875 (step 0.15) R0 3.3e3, killed by the walker's R0 rule; 19.95 (step 0.3) R0 5.6e3, killed.
Fix J, s5 (it=20 from 16.65): reached 17.55 (18 by 05:00: 40 %, missed; 20: missed). Steps of 0.15 solve to the floor in 5 to 10 iterations,
steps of 0.3 start at R0 1.2e3 to 1.4e3 and are killed. s5 was stopped by the clock at 05:10, not by a wall.
Goal table (D 20 in 8 hours): s2 70 %: reached. s3 45 %: no, 19.7613. s4 15 %: no, 19.725. s5 10 %: no, 17.55.
Whole-task forecast "none of bound, tolerance, precision stops the walks": held. "The wall of s2 and s3 is the walker's, not the solution's": held for s2
(reached 20) and failed for s3 (19.76 is the start's, Fix G).
