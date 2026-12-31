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
