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

## omega 9.996 and 11.438 (written 03:21 UTC, before any of these solves)
The solutions there have l 6.197 and 6.405 (sol_l.py), so l 5.3, 5.6, 5.9 are 0.3 to 1.1 below them, where the tail leads:
the stored solve at omega 9.996, l 5.519 reads 32.6 with tau/source 2.2, which is not K. So the shapes are set above the
solution by 0.3, 0.6, 0.9: l 6.5, 6.8, 7.1 at omega 9.996 and 6.7, 7.0, 7.3 at 11.438.
- ln|K| at the middle shape: 4.80 +- 0.05 at 9.996, 5.13 +- 0.05 at 11.438.
- The three l agree within 0.03: at 9.996 p = 0.6, at 11.438 p = 0.6. The dependence on l ends near omega 8.
- Turns -0.25 +- 0.01 at both.
- 33 harmonics against 41 at 11.438 differ by less than 0.02: p = 0.5.
- The solver runs at these shapes as built: p = 0.6. One solve 10 to 40 min.

## exp(-2 l) (written 03:22 UTC; the pilot at omega 11.438 l 7.3 was running, nothing of it read)
ln|K| = L - C exp(-2 l), from `low_k.py level` (data/ladder_low_k_level.csv):

| omega | L | C | best exponent |
|---|---|---|---|
| 3.0 | 1.714 | 8127 | none (0.05) |
| 3.5 | 2.115 | 8250 | 0.65 |
| 4.0 | 2.445 | 6977 | 1.55 |
| 4.5356 | 2.759 | 5798 | 1.85 |
| 5.1157 | 3.067 | 5887 | 1.40 |
| 5.8409 | 3.452 | 9295 | none (0.05): the steps grow, 0.028 then 0.034 |
| 7.9626 | 4.146 | -7456 | none: ln K falls, 4.202 at l 6.0 to 4.153 at 6.8 |

So the form is good at 4.0 to 5.12 only, and the stored 7.9626 readings already go the other way. The size does not
follow one power of omega: flat from 4.54 to 5.12, then 1.6 times at 5.84.

What it gives, below the level, at the three shapes (rise of ln K from the first to the last):

| omega | shapes | C of 4.5356 | C as omega^1.89 |
|---|---|---|---|
| 9.996 | 6.5, 6.8, 7.1 | 0.013, 0.007, 0.004 (rise 0.009) | 0.054, 0.030, 0.016 (rise 0.038) |
| 11.438 | 6.7, 7.0, 7.3 | 0.009, 0.005, 0.003 (rise 0.006) | 0.047, 0.026, 0.014 (rise 0.033) |

My own forecast: ln K moves by less than 0.03 over the three shapes at both (p 0.6, as above), and does not rise by the
omega^1.89 amount (p 0.75).

2027-01-02 05:09 UTC, larger J (the J 480/600 solves reach S/S0 0.70 to 1.45 at the top power, so the reading, which
keeps S/S0 <= 0.72, is empty or has 4 powers).  New solves: omega 9.996 l 6.5 J 600, l 6.8 J 700, l 7.1 J 800; omega 11.438 l 6.7
J 800, l 7.0 J 900.  Top S/S0 about 0.55 to 0.6.  Time: 10 to 45 min each, 1 thread each, three at once.  Result: ln K at
omega 9.996 l 6.5 is 4.80 +- 0.05 with turns -0.25 +- 0.01.  The J 480 solve reads 14.0 with turns +0.08 at its 4 top powers:
if J 600 reads that too, the forecast is refuted.

2027-01-02 05:28 UTC.  omega 9.996 l 6.5 J 600 reads ln K 13.72 +- 0.025, slope -1.6 per unit ln S, turns +0.05:
the forecast of 4.80 and turns -0.25 is refuted for that solve.  J 480 reads 14.0 at its 4 top powers, 0.4 from J 600 at the
same S.  Test: a solve at l 6.35 started from solution 36 itself (l 6.197), J 600, 15 to 20 min.  Forecast: if the walk to
l 6.5 went to another state, l 6.35 reads 4.8 +- 0.3 with turns -0.25 +- 0.02; if it reads above 7 the fault is not the walk.

## l 6.42 at omega 9.9960, J 600 (written 2027-01-02 07:25 UTC, before the run)

l 6.35 reads 4.64 and l 6.5 reads 13.72 from both walks.  Done by 08:05.  If ln K reads 4.8 +- 0.5 here, what breaks
the reading sets in sharply above 6.42.  If it reads near 9, the extra grows with the size term, and the formula lacks a
term.  Forecast: 9 +- 2.

## 41 harmonics at omega 9.9960 l 6.5 (08:05 UTC, before the start)
Start from w10.00_g's J 332 state, solve J 332 and then J 480 with 41 harmonics; done by 08:30.
Forecast: the top coefficients Y_j0 (j 440 to 479) agree with 33 harmonics to 1e-3 (relative), so the large reading
at l 6.5 is not truncation (p 0.9).  If they differ by more than 0.1, the l 6.5 readings are void.

## Scores, part 2 (08:07 UTC)

| forecast | result | score |
|---|---|---|
| ln K 4.80 +- 0.05 at 9.996, middle shape (l 6.8) | not read yet; 13.72 at l 6.5 | missed at l 6.5 |
| ln K 5.13 +- 0.05 at 11.438 | 29.76 at l 6.7, J 800 | missed |
| three l within 0.03 at 9.996 and 11.438 | no shape at l >= 6.5 reads a usable K | not testable |
| turns -0.25 +- 0.01 | +0.05 at l 6.5, +0.32 at 11.438 | missed |
| exp(-2 l): 0.013 to 0.054 below the level | no usable pair of shapes; the reading swings 0.25 within a solve | not testable |
| from l 6.35: 4.8 +- 0.3, turns -0.25 +- 0.02, if the walk was at fault | 4.64, -0.256 | within; but the walk from l 6.35 to 6.5 then gave 13.72 again |
| l 6.42: 9 +- 2 | 4.80, turns -0.248 | missed |

The 9.996 readings at l 6.35 and 6.42 each arch by 0.25 in ln K over S/S0 0.52 to 0.72, and differ by 0.08 to 0.22 at
the same S.  The +- of 0.005 there is the spread over fit choices and does not cover that.

08:35 UTC, at J 332 (not where the forecast was made): 33 and 41 harmonics differ by up to 16 (relative) in |Y_j0|,
j 292 to 331.  Those walk states are not resolved in harmonics.  J 480 still running.
