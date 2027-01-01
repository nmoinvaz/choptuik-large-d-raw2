# Forecasts (aim12)

## F1, written 2027-01-01 04:07 UTC: the known case (solution 1 at D 12, stored tuned run)

Commands of raw I1331-cutpick-dh370 (r42, scripts/r4_step3.sh). The cone file of that run is not in the raw data, so it is made
again here (ray stage in float64, then recone in double-double at r3's stored p).
- Time: ray 5 min, recone 10 min, bisection 45 to 90 min on 4 processes (machine loaded).
- Result: both ends hold 16 half echoes (+-2) within 2 % of .0545, echo 2.3892; the recone's aimed u* within 1e-5 of 0.7461945;
  p* within 1e-8 of 3.79e-11 (not the same digits: the cone is remade).

## F2, double-double borders (written 2027-01-01 04:59 UTC, before the runs)
Four bisections (modes 1 and 2, eps 1e-2 and 1e-3), J = 60, from width 2e-8 to 1e-22, 4 processes.
Time: 20 to 40 min. Result: the two mode-2 starts hold solution 1 (gap ratio within 0.005 of 0.3028) for at least 8 half echoes, more
than the 3 to 5 that float64 shows; the distance to solution 1 falls and then grows by about 13 per half echo before the
ends separate. The mode-1 starts reach solution 1 too, later. Both ends of each bracket share all but the last 3 zeros.

## F3, final double-double borders (written 2027-01-01 05:51 UTC, before the runs)
Start data from the J = 80 reference states, C = 0.45, margin 1.6.  Four starts on J = 60 and one of them on J = 80, from the
float64 border +-3e-8 to 1e-22, 5 processes.  Time: 30 min on J = 60, 60 min on J = 80.  Result: every start holds solution 1
(gap ratio within 0.005 of 0.3028) for 8 to 12 half echoes; the two ends separate by 13.3 (+-0.5) per half echo; p* moves from
float64 by less than 1e-8; J = 80 and J = 60 agree on p* to 0.1%.

## Score of F3 (2027-01-01 06:26 UTC)
Time: J = 60 took 13-16 min (forecast 30), J = 80 took 30 min (forecast 60).  Held: 8 to 12 half echoes within 0.005 of 0.3028:
J = 60 m1 e1e-2, m1 e1e-3, m2 e1e-2, m2 e1e-3 and J = 80 all hold it to the end of what the two ends share; see the table.
Separation 13.3 +- 0.5 per half echo: to be read from aim_tune_zeros.csv.  p* float64 to double-double under 1e-8: yes.
J = 80 against J = 60, m2 e1e-3: -3.3333466e-4 and -3.3347432e-4, 0.04% apart (forecast 0.1%).

## F4, the other three starts on J = 80 (written before the runs)
Three double-double bisections from the J = 80 float64 borders.  Time 35 min.  Result: the same hold of solution 1, p* within
1% of J = 60.

## F5, a start on solution 2 itself, eps = 0 (written 2027-01-01 06:30 UTC)
Float64 has run: eps 0, 1e-5 and 1e-4 reach solution 1 after 2 to 3 half echoes near solution 2, except m2 e1e-4, which has not
reached it in the 7 zeros its ends share.  One double-double run at eps = 0, J = 60: about 20 min; 2 half echoes near solution 2,
then solution 1 for at least 10.

## F6, J = 100 for m2 e1e-3 (written 2027-01-01 06:35 UTC)
J = 60 states settle 0.1 to 1.3% from solution 1 and J = 80 states 0.02 to 0.1%, while the two reference grids agree to 4e-7,
so the offset is the run's resolution.  One double-double run at J = 100: about 80 min; distance under 2e-4, ends separating by
13.31 (+-0.1) per half echo, p* within 2e-8 of J = 80's -3.33334663e-4.

## F7, m2 eps 1e-4 in double-double (written 2027-01-01 07:09 UTC)
The float64 border shares 6 zeros and is still 0.26 from solution 1 at the sixth.  J = 60, about 15 min: solution 1 from about
zero 8 for at least 8 half echoes.

## Score of F5 and F7 (2027-01-01 07:24 UTC)
F5: 14 min; 2 zeros near solution 2, then 14 half echoes on solution 1: as forecast.
F7: 14 min; solution 1 from zero 12, not 8, and for 4 half echoes, not 8: too optimistic.  The check's rate bar fired (14.56
against 13.31): its window takes every zero with a difference of 1e-13 to 1e-2, and here the first five of them are before the
run is on solution 1.

## F8, m2 eps 1e-4 on J = 80 (written before the run)
Float64 border on J = 80, then double-double: about 35 min.  Solution 1 for at least 4 half echoes; on the zeros on solution 1
the ends separate by 13.31 (+-0.3) per half echo.

## Score of F6 (2027-01-01 07:40 UTC)
J = 100 took about 65 min (forecast 80).  Distance to solution 1 4.1e-5 (forecast under 2e-4); ends separate by 13.28
(forecast 13.31 +-0.1); p* -3.3335408e-4, 1.9e-8 from J = 80 (forecast within 2e-8).

## F9, the known case through aim_tune.py (written 2027-01-01 08:02 UTC, after the solution 2 runs)
Solution 1 plus 1e-2 of its growing mode, times 1 + p, J = 60 and 80.  About 15 and 35 min.  Result: on solution 1 from the
first or second zero, distance 1e-2 (J = 60) and 4e-4 (J = 80), ends separating by 13.31 (J = 80 within 1%).

## F9b (2027-01-01 08:06 UTC)
eps = 1e-2 of solution 1's mode makes a black hole at once: the continued mode is 12 times larger at the cone than inside.
Replaced by eps = 1e-4 and eps = 0.  eps = 0 has a known threshold: |p*| under 3e-5 (the reference states are good to a few 1e-6).

## F10, every border again with time counted from the last zero (written 2027-01-01 08:50 UTC)
The pair of s1_m1_e1e-4_J80 that read 13.02 now separates by 13.33 at every zero.  26 borders, 8 processes: about 70 min.
Result: half echoes, distances and p* (to 1e-8 relative) as before; every J >= 80 growth within 1% of 13.31; the turned runs
find no border; the held-end runs show no half echo of solution 1.

## Scores of F1, F2, F4, F8, F9 and F10 (written 2027-01-01 10:21 UTC)
F1: 16 half echoes, echo 2.3892, p -1.7168e-11: as forecast.
F2: not scored; F3's runs replaced these.
F4: all three hold solution 1; p* within 0.13% of J = 60 (forecast 1%).
F8: 11 half echoes on solution 1 (forecast at least 4); the ends separate by 13.36 (forecast 13.31 +-0.3).
F9: eps = 1e-2 made a black hole at once: wrong.  With eps = 1e-4: distance 1.2e-2 (J = 60) and 4.5e-4 (J = 80), ends
separate by 13.33 on J = 80 after the clock fix (13.02 before it, outside the forecast).
F10: about 75 min (forecast 70); 13.33; p* the same; every J >= 80 growth within 0.4%; turned runs find no border; held-end
runs show no half echo: as forecast.
