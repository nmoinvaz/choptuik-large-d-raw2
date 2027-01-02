# lowk: forecast, written 2027-01-02 00:37 UTC, before any K was read on this task

| omega | (a) | (b) | my forecast ln\|K\| |
|---|---|---|---|
| 3.0 | 0.42 | -0.21 | 0.2 +- 0.4 |
| 3.5 | 1.13 | 0.79 | 1.05 +- 0.2 |
| 4.0 | 1.69 | 1.50 | 1.65 +- 0.1 |
| 4.5356 | 2.17 | 2.08 | 2.15 +- 0.05 |
| 5.1157 | 2.60 | 2.56 | 2.59 +- 0.03 |
| 5.8409 | 3.04 | | 3.04 +- 0.05 (the test of the law) |

- (b) is refuted at 3.0 and 3.5. (a) holds to 0.1 down to 3.5 and may miss at 3.0.
- Angle of K: within 0.05 of -1/4 turn down to 4.0, further off at 3.0.
- The three l agree within 0.03 at omega 4.5356 and above; at 3.0 and 3.5 I expect this to be harder.
- The sqrt law's slope fitted on held readings lands within 0.15 of 0.9055.
- Time: 1 to 2 h of solves with 3 threads.

## Wide range of the shape at omega 7.9626 (written 01:42 UTC, before any of these readings)
- Source: the stored octo-double solves at l 5.9, 6.0 (J 400) and 6.8 (J 610, M 33 and 41), read with A(S).
- ln|K| less A(S) moves from l 5.9 to 6.8 by less than 0.1; most likely within 0.05 (K depends on omega alone).
  The count (-0.04 per 0.1 in l) would give -0.36. I put 0.65 on |move| < 0.1, 0.2 on -0.36 +- 0.1, 0.15 on neither.
- l 6.8, M 33 and M 41 differ by less than 0.02.
- Within one solve, over its powers, ln|K| less A(S) is flat to 0.05. Without A(S) it is not.
- Time: 10 minutes.

## New held solves at low omega (written 02:01 UTC, before their readings)
Rust solver, M 17, J up to 350, three shapes per omega. Time: one shape about 10 min, three at a time.
Forecast: at 4.5356 the three l agree within 0.03 after the wave fit: probability 0.5; ripple larger than at 7.96.

## M = 33 and 41 (written 02:44 UTC)
At 5.8409 l 6.25, M 41 agrees with M 33 (3.42) within 0.01: probability 0.9. At 5.8409 the three l at M 33 agree
within 0.08 (against 0.19 at M 17): 0.5; within 0.03: 0.25.

## Down toward the solution's shape (written 03:01 UTC)
At 4.5356 the solution has l 4.317. Going down at the slope seen above, ln K at l 4.7 is 2.51 +- 0.04 (2.61 at 5.3 less
0.6 x 0.17). If instead ln K levels off below 5.3, it stays at 2.60 or more. Probability of 2.51 +- 0.04: 0.6.

## Scores (written 03:11 UTC)
| forecast | result | score |
|---|---|---|
| ln\|K\| 0.2, 1.05, 1.65, 2.15, 2.59, 3.04 at omega 3.0 to 5.84 | 1.66, 2.06, 2.39, 2.70, 3.03, 3.39 at l about 6 with A(S) | missed; less the 0.24 offset of A(S) at 7.96, 3.0 is still 1.2 high |
| (a) holds to 0.1 down to 3.5 | below the moved reading by 0.29 at 4.5356 and 0.69 at 3.5 | missed |
| (b) refuted at 3.0 and 3.5 | refuted at l about 6 | met |
| angle within 0.05 of -1/4 down to 4.0 | -0.309 at 4.0, off by 0.059 | missed, narrowly |
| three l agree within 0.03 at 4.5356 and above | 0.10 at 4.5356, 0.06 at 5.8409 | missed |
| sqrt slope within 0.15 of 0.9055 | not fitted, the sqrt law was withdrawn | not scored |
| solves 1 to 2 h | about 70 min | met |
| move 5.9 to 6.8 at 7.9626 below 0.1 (p 0.65) | -0.04 | met |
| l 6.8, M 33 and 41 within 0.02 | 0.001 | met |
| within one solve flat to 0.05 with A(S) | drift up to 0.33 per unit ln S | missed |
| one shape 10 min; ripple larger than at 7.96 | 2 to 5 min at omega 4.54; ripple not larger | missed |
| three l at 4.5356 agree after the wave fit (p 0.5) | 0.10 apart | missed |
| M 41 within 0.01 of M 33 at 5.84 l 6.25 (p 0.9) | 0.001 | met |
| at 5.84 three l within 0.08 at M 33 (p 0.5); within 0.03 (p 0.25) | 0.062 | first met, second missed |
| ln K 2.51 +- 0.04 at 4.5356 l 4.7 (p 0.6) | 2.285 | missed |
