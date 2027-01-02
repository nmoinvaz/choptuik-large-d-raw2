# Forecast, written 2027-01-01 22:39 UTC before any residual of a mapped start

Question: why does a step of 0.01 below D 3.5 start at residual 2?

F1. The RT state of solution 4 at D 3.5 (walk/M160/3.5.rts), mapped to a flow start by `flow_period.py start`, has a first
    residual of 1e-2 to 1 in the flow program, because the closing operator gains 7e7 and the map is good to about 1e-8.
    The state at D 3.45 and 3.4 has the same size. So a stored state is no better start than my extrapolation: the
    start's accuracy (1e-9 in the state) is the bar, not the step in D.
F2. If F1 holds, the flow state at D 3.5 converged by flow (residual 1e-22) differs from the mapped RT state by 1e-8 to 1e-6,
    mostly near the cone (series b and ln X > -1), not in the core.
F3. The extrapolated start at 3.45 differs from the true flow state by 1e-4 to 1e-2 (so the step of 0.05 is not inside the
    Newton region), with its largest difference in the cone series or in the domains next to the cone, and the
    difference is mostly smooth in the piece index.
F4. Then the repair is a start accurate to 1e-8: extrapolate with 3 to 4 states in a variable that removes the phase
    (the clock shift of the cone), and step 0.01 or less; a first step of 0.005 from D 3.5 lands at a residual under 1e-3.
    If the step of 0.005 already lands at about 2, the repair is not the step but the map, and F4 is wrong.

## Added 2027-01-01 23:09 UTC after the first two residuals
Measured: the RT state mapped at D 3.5 has residual 1.095 (points 1.1 in pieces 3 to 5 at ln X -6.7 to -8.3, series 3.3e-2); at D 3.45 it
is 4.48. Stored states are no better start than a walk. The walk of five_low started at 0.6 at D 3.5 (0.4 at 3.6, 0.27 at 3.55, 0.13
at 3.7) and converged, so a first residual near 0.5 is normal here and 2 is past it. The states at 3.7, 3.6, 3.55, 3.5 on the grid G1
(n0 20) are in sol/g1_s4_*.txt. `flow_period resid` gives the first residual in 1.4 minutes on one thread.

F5. predict at 3.5 from {3.7, 3.6, 3.55} gives 0.3 to 1 (reproduces the walk).
F6. predict at 3.45 from {3.6, 3.55, 3.5} gives 1 to 3 (it is the failing step; the closer states do not help much).
F7. predict at 3.475 from the same three gives 0.1 to 0.5 (error falls like step^3).
F8. predict at 3.45 from four states {3.7, 3.6, 3.55, 3.5} is at least 2 times lower than F6.
F9. predict at 3.49 from the three gives 0.01 to 0.05. If it gives about 2, the error does not scale with the step and the
    fault is not the order of the predictor.

## Added 2027-01-01 23:23 UTC after the predictor scans (resid of predicted starts, G1 grid, states 3.7 to 3.5)
T0 3.5 from {3.7,3.6,3.55}: 0.241 (F5 held, a little under 0.3). T1 3.45 from {3.6,3.55,3.5}: 0.312 (F6 refuted: 1 to 3 forecast).
T2 3.475 from the three: 0.0797 (F7 held). T3 3.45 from four states: 0.0585, 5.3 times under T1 (F8 held).
T4 3.49 from the three: 0.0199 (F9 held). So the error of the start falls with the step about as its square (0.0199, 0.0797, 0.312 for steps
0.01, 0.025, 0.05). My failed starts of last time had states 0.2 apart in D (3.9, 3.7, 3.5) or one state with a period guess: that, not the
first 0.01 below 3.5, gave residual 2.
F10. solve at 3.45 from the four-state start (residual 0.059) converges in 8 steps or fewer, and its period is within 1e-8 of the stored
     RT value 18.113619062153 (G1 grid, n0 20; at 3.5 the G1 walk differs from the stored value by 4e-10).
F11. The same recipe (four states at spacing 0.05, step 0.05) gives 3.4 at a start residual under 0.3 and converges.

## Result of F10, F11 (2027-01-01 23:57 UTC)
F10 held: s4 D 3.45 G1 solved in 3 steps, 837 s on 2 threads, period 18.1136190615111636, stored RT 18.113619062153 (-6.4e-10).
F11 held: s4 D 3.4 from {3.6,3.55,3.5,3.45}: start residual 0.0828, 4 steps (the first halved), 1051 s, period 18.4552687475043,
stored 18.455268750360 (-2.9e-9). Both on the grid G1 (n0 20) only; the second grid is pending.
Where the start is off (`flow_period diff`, solved 3.45 against each start, moved to one grid):
  old start {4.5,4.0,3.5}: period +1.8e-2, |dU| up to 7.1 (as large as U) in pieces 3 to 7 at ln X -5 to -9 and 1.8 to 2.2 elsewhere
  three states at 0.05: period +2.5e-4, |dU| 0.28 at piece 5 (ln X -6.2)
  four states at 0.05: period -1.95e-4, |dU| 8.6e-3 at piece 6 (ln X -7.65), 1e-3 elsewhere

## s4 D 3.275 (written 2027-01-02 00:59 UTC, after the lanes were launched, before any of their results)
Walk start from four states {3.45,3.4,3.35,3.3} at step 0.025: residual 1.03, Newton step 0.03 of 5.25 (first step tiny, not a start).
The step 0.05 to 3.3 gave 0.35, 3.35 gave 0.16, 3.4 gave 0.083: the start error grows about x2 per step of 0.05 as D falls.
F12: the residual at 3.275 is 1.0 because the solution branch curves (period and shape); a start of fewer and closer states
  (lane B: {3.35,3.3}, 2 states; lane A: {3.4,3.35,3.3}, 3 states) will be worse or the same (0.5-3); more states (lane C at 3.25 from 4) worse.
F13: a start by three states at 3.3 from {3.5,3.45,3.4} (lane E, step 0.1 from the last state) gives 0.5-2, which would say step 0.05
  with four states is the limit near 3.3, not the number of states.

## Results of the 3.275 lanes (read 2027-01-02 01:10 UTC)
Start residual at 3.275: two states {3.35,3.3} 2.87; three {3.4,3.35,3.3} 0.907; four {3.45..3.3} 1.033; four at 3.25 0.972.
F12 held in part: two states are worse (2.9), three and four states are alike (0.9-1.0). The residual at 1 does not grow with the step:
it sits in pieces 3 to 6 at ln X -5.5 to -10 (same pieces as at 3.3, 3.35), where the grid level j grows by one per 0.05 in D (pieces 5-9: 24 to 28).
The predictor of this tree already takes out the clock zero and scales the place between the core and the cone (`predict`), so the
"phase first, clock that follows the cone" of the task is in place; what is left is the step and node spacing.
Lane E (3.3 from three states 0.1 apart) is running.
F14 (solution 5, G1, walk_s5.list = {3.6, 3.567, 3.533, 3.5}; targets 3.45 then 3.4, written 01:08 UTC before the run):
  start residual at 3.45 in 0.1-0.5 (nodes 0.033-0.067, step 0.05 from the last); solve converges in 4-6 steps;
  at 3.4 start residual 0.1-0.6, converges. Solution 5 at 3.4 needs about 1.3 times the time of solution 4 per step (more pieces with large j).

## Results 01:35 UTC
Lane E: 3.3 from three states 0.1 apart: residual 2.57 (F13 held a little above 0.5-2): step 0.1 is too long; four nodes at 0.05 gave 0.35.
F14 part 1 held: s5 D 3.45 G1 start residual 0.1225, solved in 5 steps (0.123 -> 0.061 -> 0.030 -> 2.2e-3 -> ...), 1431 s.
F15 (second grid, G2 = n0 26 nn 30 nf 22 k 60, written 01:36 UTC): the four G1 states (s4 3.45, 3.4; s5 3.45, 3.4) each solve on G2 from the
  G1 state in 2-4 steps; the period moves by under 3e-9 (s4's G1 period is 6.4e-10 and 2.9e-9 from the stored RT value); G2 time per solve 1.5-2.5 times G1.

## Results 03:03 UTC
Solution 5 at 3.4 G1: start residual 0.275, 9 Newton steps (three damped, it 2-3 went up 0.090 -> 0.096 -> 0.113), 3165 s; F14 held for the start and for convergence, not for time (2.2 times 3.45's 1431 s).
F15 part 1: s4 3.45 G2 solved from the G1 state in 3 steps (start residual 3.5e-5), 1633 s, period 18.11361906213086 (stored RT 18.113619062153: -2.2e-11; G1 was -6.4e-10).
  G1 to G2 moved the period by +6.2e-10: held (under 3e-9).
F15 part 2 refuted: s5 3.45 G2 (start residual 1.6e-4, 1979 s) is 22.77240835785, G1 was 22.77240904012: moved by -6.8e-7 (3.0e-8 relative). G1 is not an accepted grid for solution 5 here.
F16 (written 03:03 UTC): s5 3.45 on a third grid, n0 32 nn 30 nf 22 k 60, from the G2 state, will agree with G2 to under 1e-8 in the period (G2 is near converged at the 1e-8 level),
  and G2 for s5 at 3.4 will differ from its G1 by 1e-6 to 1e-5 (the error grows with falling D).

## Results 03:58 UTC
F16 part 1 refuted: s5 3.45 on n0 32 nn 30 nf 22 k 60 (G3 here), from the G2 state: 22.77240897104 (3 solves: G1 ...904012, G2 ...835785, n0 32 ...897104), residual 4e-15 after 2 steps, 2298 s.
  The period moves by 6.8e-7 from G1 to G2 and by +6.1e-7 back from G2 to n0 32, so it is not converging in n0 alone (G1 n0 20 nn 24 nf 18 k 50; G2 n0 26 nn 30 nf 22 k 60).
F17 (written 03:59 UTC): s5 3.45 on n0 32 nn 36 nf 26 k 64 (nn, nf, k raised) moves the period by more than 1e-8 from the n0 32 nn 30 value, (1e-7 to 1e-6),
  i.e. the variation of 6e-7 comes from nn/k and not from n0; if it moves by under 1e-8 the variation comes from n0 26 being an odd grid.
  (s4 3.45, G1 to G2: 6.2e-10, and both within 6.4e-10 of the stored RT value: s4 does not show it.)

## Results 04:20 UTC
s5 3.4 G2 (n0 26): 23.22573021313, G1 23.22573021049: +2.6e-9 (1.1e-10 relative); 4628 s, three damped steps first (1.2e-2, then back up), so the G2 solve passed through periods 23.225695 and 23.225723 before settling.
So s5 at 3.4 agrees on two grids to 1e-10, while at 3.45 the n0 26 value sits 6.8e-7 below G1 and n0 32.
F18 (written 04:21 UTC): s5 3.4 on n0 32 nn 30 nf 22 k 60 from the G2 state agrees with G2 to under 1e-8 in the period; about 80 min on one thread.

## Results 04:57 UTC
F17 (n0 32 nn 36 nf 26 k 64, s5 3.45): 22.77240896244, 8.6e-9 below the n0 32 nn 30 value (...897104), 6.4e-9 below G1 (...904012): held the second way (under 1e-8): n0 26 (G2, ...835785) is the odd grid, 6.6e-7 below the rest.
F18 held: s5 3.4 on n0 32 nn 30: 23.22573021313072, G2 ...1305: +2e-13; G1 -2.6e-9. Two grids agree to 1e-14 relative.
F19 (written 04:58 UTC): s5 3.45 on n0 40 nn 36 nf 26 k 64 from the G4 state, 2 threads: the period moves by under 5e-9 from G4's (n0 converged at the 1e-9 level); time 60-90 min; cap to stop it is 06:10 UTC.

## Result 06:01 UTC
F19 refuted: s5 3.45 on n0 40 nn 36 nf 26 k 64: 22.77240904040084 (3804 s, 2 threads), +7.8e-9 above n0 32 nn 36, +2.8e-10 above G1. The periods are not ordered in n0 at 1e-8.

## Moved starts of solution 5 (written 2027-01-02 06:25 UTC, before the runs)
Task from t5: s5 at 3.4 on G1 (n0 20 nn 24 nf 18 k 50) and at 3.45 on n0 32 nn 30 nf 22 k 60 (G3's grid), each from the converged state with h moved by +0.02 and -0.02
(period +-0.04); stop rule 3 hours of CPU per job. 2 jobs at a time, 2 threads each.
F20: each moved start converges (residual under 1e-13) to the unmoved period within 1e-9 at 3.4 (G1 ...2104897) and within 1e-9 at 3.45 (G3 ...89710), in 6 to 12 Newton steps
  (the start residual is around 1 to 10); time per solve 1 to 2 hours on 2 threads. If one climbs to another solution or fails, its log says NOT SOLVED and the table leaves that D unaccepted.
F21: flow_period.py table then accepts s5 at 3.4 (grids G1 nn 24, G2/G3 nn 30, moved both sides) with error 2.6e-9, and at 3.45 with error 6.8e-7 over all logs (the n0 26 row), 7.8e-9 without it.

Scored 2027-01-02 12:10 UTC: F20 confirmed at 3.4 (ends within 1.5e-17 of the unmoved G1; 3 steps, 1600 s). At 3.45 the moved starts converge in 3 steps but end 6.9e-8 above the unmoved G3 (not within 1e-9): refuted. F21: the table accepts both D (true); errors 2.6e-9 and 6.8e-7 (7.8e-8 without n0 26). Correction of F19's number: +7.8e-8.
