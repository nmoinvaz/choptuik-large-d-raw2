# forecast.md: arms (#1326), written 2027-01-01 before any run over 10 minutes

Method: one tangent of the held problem at the stored solution (ladder crate, `LADDER_TANGENT=1`, two drives: a unit change
of A and of omega, the harmonics |m| >= 3 of Y_(J+1) held at 0 by the higher harmonics of Y_0). g_A, g_w and dL come out.

## Time (one thread, fixed point, measured at solution 8: 11.2 s per drive, M 41, J 90)

Cost goes as M^2 J^2 at fixed words. The words go up with J (more integer words), so this is a floor.

| solution | M | J | predicted s per drive |
|---|---|---|---|
| 8 | 41 | 90 | 11 (measured) |
| 20 | 57 | 185 | 90 |
| 28 | 65 | 249 | 240 |
| 50 | 73 | 445 | 850 |
| 100 | 89 | 874 | 5000 |

## Results

- Pilot (8, 12, 16, 20, 28): ln of the tail's factor and of K within 0.05 of the apart columns, turns within 0.01. The slow
  terms (ln K moves with l, about 1.5 of d ell / d l) are about 2% and are taken out by the local slope of ln K in ell.
- The conjugate part (bw) stays under 3% of the forward part at every solution.
- Tail's factor ln: -3.4 +- 0.3 at 50, -2.5 +- 0.7 at 100 (no better guess than the line through the apart columns).
- The source's angle stays at -1/4 turn within 0.01.
- Digits lost at solution 20: about 30 at 1e-20 and 1e-25 (the value of LADDER_LAW.md for J 185).

## Tested from the coordinator (written before any solve)

- ln|K| is a line in ell with slope 1.54 from solution 1 to 28 and goes on.
- The tail factor's ln is -3.4 at 50 and -2.0 at 100, each within 0.15 (a line in ln omega gives -3.0 and -1.3).

## Round 2 (another agent's two ways), written 2027-01-01 22:45 UTC before the runs

(1) Shift = ln|tau| (tangent at stored J, S/S0 1.0-1.3) minus apart value: +0.43, +0.47, +0.45 at 8, 12, 16.
- 20 and 28: shift 0.45 within 0.03 each (calibration holds); 28 reads about -3.72 + 0.45 = -3.27.
- Shift versus S/S0 over 1.0-1.3: flat within 0.03 (the three values above span 0.04 over S/S0 1.0-1.28).
- 50: ln|tau| = -3.4 +- 0.15 after subtracting 0.45 (another agent's forecast); 100: -2.0 +- 0.3 (wider: shift may drift).
- Time per solution (two drives): 28 about 8 min, 50 about 28 min, 100 about 3 h at M 89 J 874.
(2) Solution 8 at M 25 and J 120, 160, 220, 300 (S/S0 about 0.8, 0.45, 0.23, 0.1):
- Reading falls monotonically to -3.51 +- 0.05 at J 220 and stays there at 300.
- The shift (reading minus apart) goes like a power of S/S0 (about linear: 0.45 at 1.0, 0.1 at 0.23).
- 141 s per state solve, about 50 s per tangent at J 220.

Round 3 launch 23:09 UTC (stored states, top power only): 36 (M65 J332, about 17 min), 50 (M73 J445, about 40 min), 75 (M65 J661, about 70 min), 100 (M89 J874, about 3.5 h), 4 processes. Words 4,3 or 5,4; a failure on words is likely at 75 and 100.

## Round 3b, written 2027-01-01 23:12 UTC before the solution 8 J 190 run
Law under test (another agent): ln|tau| = c0 + c1 sqrt(S/S0), four points J 90/120/160/220 (S/S0 1.0004, 0.5459, 0.3472, 0.2251).
My refit of the mean: -3.985 + 0.902 sqrt(S/S0), rms 0.0020 (another agent: -3.994 + 0.911 sqrt, rms 0.0013).
J 190 has S/S0 0.2727 (late() at top 3 S0, same as the others). Predictions, written before the run:
- mean of l and n: -3.514 (my refit), -3.518 (another agent's line). Fails if off by more than 0.01.
- l alone, own fit (-3.958 + 0.734 sqrt): -3.575. n alone (-3.995 + 1.036 sqrt): -3.454.
- turns: 0.021 +- 0.003.
l and n alone limits from the four J: -3.958 and -3.995 (rms 0.025 and 0.016): they meet within 0.04 at S/S0 -> 0.

## Round 4, written 2027-01-01 23:28 UTC: values taken to S/S0 = 0 at 50, 75, 100
Solution 36 was read before this entry (23:28): at S/S0 1.118, mean -3.323 (l -3.557, n -3.116), taken to zero with 0.911 sqrt: -4.286.
Rule: value at zero = reading - 0.911 sqrt(S/S0), slope from solution 8 only. Error = l/n spread (0.44 at 36).
Reference at zero (another agent): 8 -3.994, 12 -4.250, 16 -4.368, 20 -4.418, 28 -4.416. 36 (read): -4.29.
Forecast, from the rise of +0.13 between 28 and 36 carried on at 0.016 per solution: 50 -4.1, 75 -3.7, 100 -3.3,
each +-0.5 (l/n spread and the untested slope at high solutions). Differences to 28: 50 +0.3, 75 +0.7, 100 +1.1.
Not a forecast of the slope: the slope 0.911 at 36+ is assumed, not measured.
S/S0 against J at solution 8 (from late(), 6 values): 1/(S/S0) is linear in J above 120, slope 0.026 per power,
J0 about 49: S/S0 = 38.5/(J-49). So S/S0 goes like 1/n with an offset, not 1/n^2.

## Round 3c, written 2027-01-01 23:41 UTC: result of J 190 and the slope at solution 16
J 190 at solution 8 (S/S0 0.2727) read -3.5183 (l -3.5054, n -3.5309; turns 0.0213). Prediction -3.514 (mine) and -3.518 (another agent): both pass (0.01).
l alone predicted -3.575, read -3.505 (miss 0.07); n alone predicted -3.454, read -3.531 (miss 0.08). The mean passes, l and n alone do not.
Solution 16, stored J 153 (S/S0 1.2829, mean -3.337). Slope 0.911 per sqrt(S/S0) predicts:
- J 215, S/S0 0.5605: -3.687; J 290, S/S0 0.3444: -3.834. Each fails if off by more than 0.03 (l/n spread at 16 is 0.12).

## Round 4b, 2027-01-01 23:48 UTC: 75 and 100 (unchanged from Round 4, written 23:28, before either was read)
Mine, to zero: 75 -3.7, 100 -3.3, each +-0.5. another agent's: -3.3 +-0.3 at 75 and -2.4 +-0.5 at 100.
Solution 50 was read after its forecast (-4.1 +-0.5): -4.011, inside.
Solution 16 J 215 run with words 5,4 started 23:48 (state solved in 406 s, M 33).

## Score, 2027-01-02 00:05 UTC: solution 16 at J 215 and 290
J 215 (S/S0 0.5605): read -3.6760, predicted -3.687 (miss 0.011, limit 0.03): pass. l -3.673, n -3.662 (spread 0.011).
J 290 (S/S0 0.3444): read -3.8270, predicted -3.834 (miss 0.007): pass. l -3.895, n -3.758 (spread 0.137).
Fit in sqrt(S/S0), three J: limit -4.350, slope 0.895 (solution 8: -3.988, 0.9055). Turns -0.0720, -0.0680, -0.0729: flat.
The spread of l and n (0.137) is 20 times the miss of the mean (0.007).

## Round 5, written 2027-01-02 01:38 UTC: second J (and M) at 36, 75 and 100, in the A(S) convention
another agent's forecast for 100 (written about 01:00 UTC): ln|K| 5.825, ln|tau| -2.376 (A convention). Mine (blind, sqrt convention): 75 -3.7, 100 -3.3 each +-0.5.
Read: 75 -3.367 (sqrt) / -3.108 (A); 100 -2.657 (sqrt) / -2.393 (A). Scores: another agent 100 met within 0.017; mine 75 hit (0.33), 100 missed by 0.64.
Second readings, forecast now: each taken to zero with A from its own state must agree with the first within 0.03 in ln and 0.01 turns.
- 36: n36_Jup (M 49, J 352), first -4.031 (A), turns -0.2073. Time about 30 min.
- 75: n75_Jup (M 57, J 681), first -3.108 (A), turns -0.3453. Time about 40 min.
- 100: n100_Jup (M 73, J 894), first -2.393 (A), turns -0.3819. Time about 2 h 30 min.
Fails if any differs by more than 0.03 in ln or 0.01 in turns. 3 processes, memory about 6.7 GB in all.

### Scores, 2027-01-02 01:55 UTC
- 36 second reading (M 49, J 352, S/S0 0.9371, omega terms on): ln|tau| less A -4.0291, turns -0.2074; first (M 65, J 332) -4.0243, -0.2072. Differ by 0.0048 in ln and 0.0003 in turns: met (limit 0.03, 0.01). `arms_apart.py again 36` exit 0, `--mutate=noA` exit 1.
- 36 time: forecast 30 min, took 7 min 26 s (max RSS 0.52 GB). Missed by a factor 4: M 49 needs far less than M 65, and the forecast was scaled from M 65.

## Round 6, written 2027-01-02 01:55 UTC: 50 and 45
- 50: n50_Jup (M 49, J 465) against the first reading (M 73, J 445, -3.748 in A, turns -0.2711). Time 12 min (M 49 ran at 0.4 of the M 65 time at 36). Must agree within 0.03 in ln and 0.01 in turns.
- 45: n45_Jup (M 49, J 422), time 10 min. No first reading yet: n45_M65 (J 402, about 25 min) and n60 (M 65, J 532, about 45 min) follow when a slot is free. 45 and 60 forecasts for ln|tau| in the A law, from the K(omega) form 2 ln w + 0.4303 - 21.122/w^2 of the zero table and the size condition: written when their readings are about to run.
- Forecast for the first readings, A law, omega terms on, taken to S/S0 = 0, from the K(omega) forms fitted to 8..100 (2 ln w + 0.4303 - 21.122/w^2, and 1.5 ln w + 2.3200 - 9.468/w) with ln|tau| = ln|K| + size condition, and the quartic of the turns of tau in omega: 45 (omega 10.948): ln|tau| -3.868 (2-form), -3.863 (1.5 form), turns of tau -0.250; 60 (omega 12.350): -3.515, -3.510, turns -0.305. Tolerance 0.03 in ln, 0.02 in turns. The tangent gives the value at the stored S/S0, so the comparison takes it to zero with A.

### Scores, 2027-01-02 02:15 UTC (Round 6)
- 50 second reading (n50_Jup, M 49, J 465, S/S0 1.0041): ln|tau| less A -3.7505, turns -0.2721; first (M 73, J 445) -3.7478, -0.2711. Differ by 0.0027 in ln and 0.0010 in turns: met. `arms_apart.py again 50` exit 0. Time: forecast 12 min, took 17 min 45 s (max RSS 0.68 GB): missed by +48%, two other tangents and the 45 run were on the cores.
- 45 (n45_Jup, M 49, J 422, S/S0 1.0041): ln|tau| less A -3.8620, turns -0.2510. The forecast for the first reading (written for n45_M65, J 402) was -3.868 (2-form) and -3.863 (1.5 form), turns -0.250: misses 0.006 and 0.001 in ln, 0.001 in turns: met (tolerance 0.03, 0.02). This is the J 422 reading, not the first-reading run, which is still running. Time: forecast 10 min, took 15 min 39 s.
- 75 second reading (n75_Jup, M 57, J 681, S/S0 0.9925), 02:18 UTC: ln|tau| less A -3.1093, turns -0.3473; first (M 65, J 661) -3.1084, -0.3452. Differ by 0.0009 in ln and 0.0022 in turns: met. `arms_apart.py again 75` exit 0. Time: forecast ~40 min, took 39 min 59 s (max RSS 1.27 GB): met.

## Round 7, written 2027-01-02 02:22 UTC: 60 first reading and second readings at 12, 20, 28
- 60 first reading (n60, M 65, J 532): the forecast of Round 6 stands (ln|tau| -3.515 or -3.510, turns -0.305). Time about 45 min (the 75 at M 65 and J 661 took 60 min in r4 with two other jobs; 60 has fewer powers and a smaller state).
- Second readings, must agree with the first within 0.03 in ln (less A) and 0.01 in turns: 12 (n12_Jup, M 41, J 140, first M 57 J 120), about 6 min; 20 (n20_Jup, M 41, J 205, first M 57 J 185), about 10 min; 28 (n28_Jup, M 49, J 269, first M 65 J 249), about 15 min. Where a second J is a different M, a differing M-dependence at low solutions shows as a miss here and is not hidden: a miss is reported.

Scores, Round 7 (2027-01-02 02:25 UTC): 12 second reading (n12_Jup) took 1:10 against ~6 min; agrees with the first, range 0.0018 ln, 0.0067 turns. 20 second reading (n20_Jup) took 2:49 against ~10 min; range 0.0156 ln, 0.0052 turns, agrees.
28 second reading (n28_Jup) took 5:09 against ~15 min; range 0.0182 ln, 0.0029 turns, agrees. (02:28 UTC)

Round 8 (written 2027-01-02 02:30 UTC, before the run): second reading at 60 (f/up/n60_Jup.txt, M 57 J 552), ~40 min (first reading at M 65 J 532 ~45 min). Its ln|tau| less A and turns must agree with the first within 0.03 ln and 0.01 turns; I expect a range near 0.003 ln as at 50 and 75.
Scores, 45 (02:35 UTC): second reading J 422 first read at -3.8620/-0.2510 (forecast -3.868/-3.863, -0.250: hit). First reading J 402 (M 65) took 21:00 vs ~25 min, 1.0 GB; reads -3.8550/-0.2504; range 0.0070 ln, 0.0005 turns, agrees.
Scores, 60 first reading (02:53 UTC): took 31:59 vs ~45 min, 1.3 GB; reads ln|tau| less A -3.5073, turns -0.3058 against forecast -3.515/-3.510 and -0.305 (misses 0.003-0.008 ln, 0.001 turns; within 0.03 and 0.02).
Scores, Round 8 (03:14 UTC): 60 second reading (M 57 J 552) took 23:13 vs ~40 min, 1.0 GB; reads -3.5077/-0.3080, range against the first 0.0004 ln, 0.0023 turns (forecast near 0.003 ln: hit).
Scores, Round 5 (03:16 UTC): 100 second reading (M 73 J 894) took 1:33:56 vs ~2:30, 2.7 GB; reads -2.3999/-0.3844 against the first -2.3923/-0.3821: range 0.0075 ln, 0.0023 turns, agrees.
