# Solution 4 at D 4: forecasts (times UTC)

## F1, 2026-12-31 02:59, before the first determinant

Zeros of det M in the strip Re 0.4 to 4.1, Im 0 to 0.5 (each once):

| kind | forecast | range |
|---|---|---|
| growing (physical, constraint kept) | 7, all real, the seven stored | 7 to 9 |
| gauge | 0 (0, mu 0.2096 and -mu lie below 0.4) | 0 |
| breaks the constraint | 2, at rates below 1.5 | 0 to 5 |
| total | 9 | 7 to 12 |

Verdict expected: exactly seven growing modes.

Time: a real value takes about 75 s on 3 threads at M 64; a complex one is not timed yet, guess 200 s. About 4 ellipses of 48 computed
values each, 4 at a time: 3 h. The known case (M 32) 30 min, vectors and kinds 1 h, the ranges outside 1.5 h. Whole job: 6 h, done
by about 09:00 on 2026-12-31. Cap: 14 h from the start at 02:57, so 16:57.

## F2, 2026-12-31 03:31, after timing and before solution 4

One complex value at M 64 costs 277 s on one thread (k/time_M64.log, 3 values side by side), 2.2 GB a process of 3 threads. So 3
processes at once, 9 threads. F1's ellipses of 48 values were too coarse near the poles (known case, r1: 2 of 3 failed the step
check at 96 points), so each ellipse's points now come from its distance to the poles (plan.py).

| piece | ellipse re, a, b | points | computed |
|---|---|---|---|
| S4_low (0.02 to 0.45) | 0.245, 0.365, 0.66 | 350 | 175 |
| S4_P1 (0.45 to 1.35) | 0.9, 0.826, 0.62 | 304 | 152 |
| S4_P2 (1.35 to 2.65) | 2.04, 0.958, 0.75 | 64 | 32 |
| S4_P3 (2.65 to 4.1) | 3.335, 1.405, 0.62 | 64 | 32 |
| S4_P4 (4.1 to 6) | 5.05, 1.25, 0.66 | 80 | 40 |

431 values, 3.7 h: all pieces counted by 07:30 on 2026-12-31. Vectors, kinds, M 96 and the files: done by 10:00.
Expected: no zero beyond the table's in P1 to P4 of the growing kind; 0 to 4 zeros that break the constraint in low and P1.

## F3, written 2026-12-31 09:40 UTC: the two new zeros on M 96
Start: the M 64 vectors lifted to the M 96 state, two Newton steps each, one process at a time (memory).
Time: 45 min each, both by 11:30 UTC; peak memory 5.5 GB.
Result: each rate stays within 0.001 of its M 64 value. 0.4506+0.1013i keeps a constraint over 0.5 (violates).
0.7692+0.5i keeps a constraint over half its M 64 value of 0.33 (violates); the seven real ones have 1e-3 at M 64.
Changed 09:41 UTC: the lift refused the M 96 state, whose nodes differ. Each run starts instead from a
random vector at the M 64 rate, three Newton steps. A run that ends more than 0.01 from that rate found another zero.

## F4, written 2026-12-31 10:18 UTC: the rates below 0.49
The low ellipse does not close and cannot go into the table: shifted copies of complex zeros fall inside it, which the
table's check does not count. Instead two rectangles, re 0.02 to 0.25 and 0.25 to 0.49, im -0.02 to 0.52.
Time: 4 h each, side by side, done 14:30 UTC.
Zeros expected: box 1 holds mu and three complex pairs' upper zeros (near 0.086+0.441i, 0.097+0.360i, 0.099+0.326i),
box 2 holds 0.4506+0.1013i only. Each of the three breaks the constraint. Poles: box 1 has 3, box 2 has 3.

## 2026-12-31 10:48 UTC: the M 96 run at 0.451 goes on
Three steps from a random vector stopped at 0.448770+0.099652i, last step 2.8e-4, not converged (M 64: 0.450632+0.101266i).
Three more from there: 35 min, done 11:30. Forecast: it lands within 1e-6 of the M 64 rate and the constraint stays near 1.

## 2026-12-31 11:22 UTC: score of the last entry, and the M 96 runs below rate 0.45
The 0.451 run landed at 0.448774+0.099657i, 0.0025 from M 64, not within 1e-6: forecast wrong on the place, right on
the constraint (1.0). Zeros that break the constraint move with M.
M 96 for the three below 0.45: 35 to 70 min each, two side by side, all done 13:40. Forecast: each within 0.005 of its
M 64 rate with constraint above 0.5.

## 2026-12-31 11:45 UTC: the gauge rate, and how the low rectangles are recorded
The gauge zero came out at 0.2096449648 at M 64, 3.2e-6 from mu. check allows 1e-6, so it gets no table row and the
rectangle 0.02..0.25 cannot go into rt_boxes.csv; boxcheck.py applies the table's rule to it instead. It passes on the
14 boxes already in the table and fails there with a zero left out or counted twice (k/boxcheck_*.log, exit 0, 1, 1).
Forecast: rectangle 0.02..0.25 gives winding 0 (mu, 0.104, 0.087 less 3 poles), rectangle 0.25..0.49 winding -2.
M 96 for the gauge rate is queued: within 1e-7 of mu.

## 2026-12-31 12:58 UTC: the M 96 runs below rate 0.45 so far
0.104 converged at 0.088941+0.348868i after three rounds, 0.023 from M 64: outside the 0.005 forecast.
0.087 jumped to -0.026+0.429 in round 2 (residual 2e-5). Its third round is stopped and started again from a random
vector at the first round's rate, 0.0458+0.4355 (v7). 35 to 100 min.

## 2026-12-31 13:26 UTC: score of the gauge forecast
M 96 gauge rate 0.2096417618829, 1.0e-10 from mu (forecast within 1e-7: right).

## 2026-12-31 14:21 UTC: one more start for 0.087 on M 96
v7 settled after three rounds on -0.083256+0.419480i (last step 1.5e-8), a decaying rate: Newton left the zero it was
meant to follow. v8 starts at 0.072+0.457, the M 64 rate shifted as the 0.104 zero moved (-0.015+0.016i). Stopped at
15:40 if not settled. Forecast: it drifts again, as likely as not.

## 2026-12-31 14:46 UTC: box1 scored, and the fourth zero
box1 (0.02..0.25) has winding 1, forecast 0: FAIL of the forecast. boxcheck.py fails it with the three known zeros
(b1/boxcheck1.log, exit 1), so one zero is missing. From the box's sum it lies at 0.030705+0.208863i, to about 1e-3.
v9: Beyn on circles of radius 0.006 (f4a) and 0.02 (f4b) there, M 64, 6 points, 2 columns, then 2 Newton steps.
Forecast: both give one zero near that place by 15:21, and it breaks the constraint like 0.104 and 0.087.
Added 14:47: the 10:18 forecast (F4) had four zeros, so winding 1, and was right in number. The 11:45 entry dropped
the third complex zero because the circle at 0.097+0.360 held none, and was wrong. F4's place for it was rough.

## 2026-12-31 15:01 UTC: score of v9, and the fourth zero on M 96
Both circles give 0.030494+0.208989i (lambda 0.025527+0.174948i), 4e-7 apart, 2e-4 from the box's estimate: forecast right.
v10: Newton on M 96 from a random vector at that rate, up to three rounds of 3 steps, about 25 min each, stopped at 16:30.
Forecast: it settles within 0.03 of the M 64 rate and breaks the constraint. As for 0.087, it may not settle.

## 2026-12-31 15:14 UTC: 0.087 on M 96 by a circle instead of Newton
v8 round 2 jumped to -0.039+0.450 (residual 2.3e-5) as v7 did; round 3, from that vector, stopped (kill, rc 143).
v11: Beyn on M 96, circle of radius 0.035 about 0.055+0.450, which holds the three round 1 places and the M 64 rate shifted
as 0.104 was. 6 points, 2 columns. Forecast: 35 to 55 min, one zero inside within 0.03 of 0.072+0.457, constraint over 0.5.

## 2026-12-31 15:28 UTC: the fourth zero on M 96 by a circle too
v10 round 1: -0.006693+0.233479i, last step 6.1e-7, |Mv| 5.3e-11: not settled by the 1e-8 rule; round 2 goes on.
v12: Beyn on M 96, circle of radius 0.035 about 0.005+0.225, which holds that place and the M 64 rate. 6 points, 2 columns.
The v11 circle takes 2.4 GB, so both fit (6.7 GB with v10). Forecast: done by 16:25, one zero within 0.03 of 0.005+0.225,
constraint over 0.5.
15:55: v10 round 2 jumped to -0.081+0.273 (|Mv| 1.8e-5). Round 3 stopped (kill, rc 143).
16:13 score. v10: missed: round 1 ended 0.045 from the M 64 place and not settled, round 2 jumped.
v11: time right (53 min), result wrong: no zero inside the circle. v12: time right (done 16:13), result wrong: no zero
inside the circle, though it holds v10 round 1's place.
