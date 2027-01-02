# forecasts, tailfac
## 2027-01-02 00:33 step 1, before any solve
Run: omega 7.9626, alpha^2 0.05, 0.1, 0.2, J 300 and 600, M 13 (17 to check).
Forecast: about 20 min for all.  ln tau/alpha^2 meets rho(7.9626) = about -4.47 + 1.42i within 0.05 at 0.05, 0.1 at 0.1,
0.25 at 0.2 (the table of LADDER_LAW.md at omega 8).  Between J 300 and 600 ln tau at 0.2 differs by less than 0.03 at
equal S.  The correction in S at alpha^2 0.2 is smaller than 0.9055 sqrt(S/S0) by at least a factor 3.
## 2027-01-02 00:47 step 1, note
The first round (r2) left the tail's part out of ln tau: void. r1 failed in double-double (size 75 needs more words): void.
r3: same runs, fixed point 4+3 words. Forecast: J 300 done by 01:00, J 600 by 01:25.
## 2027-01-02 00:45 step 2, before the solves finish
r4: omega 7.962646, alpha^2 0.05..0.87, J 300 and 600, M 21 and 33.
Forecast: M 21 agrees with M 33 within 0.01 in ln tau up to alpha^2 0.65, not at 0.87. J 300 M 33 ends by 01:45, J 600 M 33
by 03:00. At 0.87 ln tau at small S is -4.2 +- 0.4 and its angle -0.8 +- 0.2 rad (the task's figure: -4.42 - 0.79i at 0.908).
## 2027-01-02 01:10 second round (r5), before the solves
A(S) of sqrtlaw.py in the reading (no fitted number). Forecast: ln tau is flat in S to 0.01 up to alpha^2 0.8 and to 0.03
at 0.89; M 21 meets M 33 within 0.005 up to 0.8, within 0.03 at 0.89. omega 7.96 and 5.84 end by 03:00, the J 600 chains
by 04:30. At 0.87, omega 7.96: ln |tau| -4.0 +- 0.4 (the new factor lifts the old -4.4 by about 0.25), angle -0.7 +- 0.2.
## 01:23 step 1 scored
ln tau/alpha^2 at 0.05, 0.1, 0.2: -4.62+1.21i, -4.72+0.92i, -4.70+0.31i, toward rho = -4.46+1.45i: PASS at 0.05, and the
approach is the alpha^4 term.  Forecast misses: 0.25 at 0.2 is met, 0.05 at 0.05 is not (0.28).  J 300 against J 600: within
0.0008 (forecast 0.03): PASS.  The correction in S is not a square root: with A(S) there is none left (drift below 0.002).
## 01:52 r12, omega 24 and 28 at alpha^2 0.025 .. 0.15, J 300 and 450 (blind: no number used for them)
Time: 45 min.  Result: free rho within 0.15 of ladder_law_resonance.rho; |rho_2| 28 to 35 and 34 to 45 (power 1.4),
angle at 24 = angle at 20 + 2.2 to 2.4 = 0.6 to 0.8, at 28 = 2.8 to 3.2.
## 02:15 r13, the far shapes (omega 12 to alpha^2 0.8, 16 to 0.65, 11.44 to 0.8, 13.59 to 0.65, 7.96 to 0.9)
Time: about 3 h (100 to 1000 s a Newton step on a loaded machine, 15 to 25 steps).  Result: ln R = ln tau - ln F0 stops
moving with alpha^2 above 0.65 at omega 8 in size (-1.65 to -1.5) but not in angle; at 12 it still moves at 0.8.
## 02:56 r18, alpha^2 0.5, 0.65, 0.8 again at a second J and scale (omega 7.962646)
Time: 30 min.  Result: within 0.005 of the J 220, a 0.0074 readings in ln tau at 0.5 and 0.65, within 0.02 at 0.8.
## 03:04 solution 20's alpha^2 0.9079 at omega 7.962646, written before the values at 0.90 exist
Method (tailfac.py ahead): ln R = ln tau - ln F0 from alpha^2 0.8 to 0.90, near part off, carried by a parabola through
the last three shapes; the error is the spread over line, parabola, cubic and one line through all.  Expected from the
points to 0.895: ln|tau| about -4.11, angle about -0.76; the tangent reading there is -4.145, -0.666, so I expect the
angle to miss by about 0.09.
## 03:10 scored: ahead to 0.9079 gives -4.11..-4.16, -0.726..-0.750 (data/tailfac_ahead.csv); tangent -4.145, -0.666
The size agrees, the angle misses by 0.06 to 0.085.  Next (r21): held solves at 0.902 .. 0.9085, M 21.  If the reading
is far + K e^(size + i pi phase) with one K, it goes to zero near solution 20's shape only if K's angle is the held one.
## 03:14 solution 8 (omega 5.841, alpha^2 0.8705), written before r22
From 0.8 .. 0.85 (ahead, near part off): the tangent reading there is about -3.77, +0.13 rad.  If the held value's angle
comes out lower by about 0.07 again (0.06), the tangent reading is off at both.
## 03:33 scored: solution 8
Held far part at 0.8705: -3.74, +0.136 .. +0.16 rad against the tangent -3.77, +0.13.  The forecast that the angle would
come out lower again FAILS: there is no gap at solution 8.  Readings at the two solutions' shapes vanish (e^-7.3,
e^-8.5), which checks the held solves against the stored solutions with no shared fit.
## 03:34 r24, omega 9.996 to 0.87, 11.4376 to 0.9, 12 to 0.87 by continuation
Time: 40 min.  Result: at 0.87 each within 0.05 of the value carried from its shapes up to 0.8 in ln R.
## 03:37 forecast for omega 9.996 and 11.438 from the 7.96 and 5.84 tables alone, written before those values exist
Form: ln R linear in omega through 5.84 and 7.96 at the same shape (far part; above 0.86 the 5.84 and above 0.904 the 7.96
value is the two-part fit carried on).  Expected to be poor: at 0.8 the same form misses omega 12 by 0.8 in ln.
alpha^2 0.87  ln R(7.96) -1.681-0.694i  ln R(5.84) -1.604+0.139i  ->  omega 9.996: ln -3.885 angle -1.492 | omega 11.4376: ln -3.938 angle -2.058
alpha^2 0.89  ln R(7.96) -1.664-0.729i  ln R(5.84) -1.567+0.120i  ->  omega 9.996: ln -4.069 angle -1.542 | omega 11.4376: ln -4.134 angle -2.119
alpha^2 0.90  ln R(7.96) -1.640-0.750i  ln R(5.84) -1.535+0.111i  ->  omega 9.996: ln -4.157 angle -1.574 | omega 11.4376: ln -4.229 angle -2.159
alpha^2 0.91  ln R(7.96) -1.602-0.763i  ln R(5.84) -1.492+0.101i  ->  omega 9.996: ln -4.239 angle -1.592 | omega 11.4376: ln -4.314 angle -2.179
## 03:55 step 5: periods of solutions 10, 15, 24, 33, 45, 60 from the balance, K and tau from the held table
Written before the values at omega 9.996, 11.4376 and 6.6 above 0.87 exist.  Time of the step: 10 min after they do.
Error of the period in per cent, either K form: 10: 0.2; 15: 0.15; 24: 0.1; 33: 0.08; 45: 0.08; 60: 0.3 (its omega, 12.35, lies
past the last table omega 11.44).  Against tau = 1: +6.3, +4.2, +2.5, +1.72, +1.13, +0.71.
A guess from an error of 0.05 rad in the angle of tau and the interpolation in omega, not a bound.
## 04:24 scored: omega 9.996 at 0.87
(-3.55, -1.42) from J 340 and 360, M 21, against the forecast (-3.885, -1.49): ln misses by +0.33, angle by +0.07.
## 05:05 scored: step 5 on the table of this time
With a spline in alpha^2 the misses were 0.15 to 1.07 per cent (the spline gave ln tau = +4 at omega 9.65): forecast FAILED.
With the weighted cubic of ln R, 10, 15, 24, 33: +0.25, +0.23, +0.16, +0.10 (forecast 0.2, 0.15, 0.1, 0.08: met within a
factor 1.6); 45, 60: +0.03, -0.04, before the states at omega 11.4376 and 12 are in.

07:36 UTC, walk.py (running since 07:24): ln|tau| of the far part, from ln R held at its value at omega 9.996 (-1.42)
and 11.44 (-1.10) and carried to 12 (-0.95): 11.44 at 0.89 -3.41, at 0.90 -3.52; 12 at 0.83 -2.78, at 0.85 -2.93; each
+-0.08.  11.44 reaches 0.89 by 08:20; 12 passes 0.83 by 08:20; 0.91 at 12 is not reached by 09:00.
07:56 scored so far: 12 at 0.83 (M 29) ln|tau| -2.784 against -2.78: met.  12 did not pass 0.83 with M 21, which the
forecast did not foresee.  11.44 at 0.87 -3.210.
08:13 scored: 12 at 0.85 ln|tau| -2.980 against -2.93: met (0.05 of 0.08).
09:12 note: periods of 45 and 60 move by 0.1 per cent with the top shapes that enter; value above 0.875 now needs two J.
