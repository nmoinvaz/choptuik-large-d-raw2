# Forecasts for solution 12 (written before the runs they forecast)

## Periods at finite D, written 2027-01-01 03:55 UTC, before any solve of solution 12 at finite D
From `solver/inner_conv/s12_forecast.py write` (data/s12_forecast.csv). The brief's own forecast at D 20 is 4.2178.

| D | law (limit_next.py) | law with the three-number phase |
|---|---|---|
| 1000 | 0.996269824 | 0.974588701 |
| 300 | 1.116222920 | 1.106904579 |
| 100 | 1.470080666 | 1.470598930 |
| 60 | 1.850676050 | 1.848631310 |
| 45 | 2.193349849 | 2.183216598 |
| 36 | 2.562132496 | 2.539190421 |
| 30 | 2.959175415 | 2.918919072 |
| 27 | 3.240511221 | 3.186236219 |
| 25 | 3.475584926 | 3.408663502 |
| 24 | 3.611831187 | 3.537232877 |
| 22 | 3.932531465 | 3.838961421 |
| 21 | 4.122844436 | 4.017471782 |
| 20 | 4.338268254 | 4.219093129 |

Mine at D 20: 4.2191 (law with the three numbers). At D of 60 and above I expect the plain law to be the closer one.

## Known case: solution 11 D 30 M 89 J 860, one thread (written 04:00 UTC, before the run)
Forecast: 2 Newton steps, 5 to 15 min, stored period 2.825046587592 met within 1e-8.

Scored (07:05 UTC): period met, difference +1.8e-13; 11376 s against 5 to 15 min, a miss by 13 to 38 times. Cause: the default fixed point of 4+2
words on one thread at idle priority (2850 s a step). The stored walk ran in double-double. Pilot (pilot/pilot.log, 07:06 UTC): double-double,
6 threads, below normal: 45 to 50 s a step, |R| 4e-29.

## Known case in double-double, and its control (written 07:10 UTC)
Forecast: the same run in dd: PASS, under 5 min; --mutate=D (D 30.01): FAIL, exit 1, under 5 min.

Scored (07:13 UTC): dd PASS, +1.8e-13, 140 s; --mutate=D FAIL exit 1 (-7.3e-04), 143 s. s12_forecast.py check exit 0, --mutate=shift exit 1.

## Walk of solution 12 from D = infinity to D 30 (written 07:15 UTC)
Forecast: 22 D and a few halved steps, 40 to 90 min on 6 threads, under 2.5 GB a solve. Periods within 0.2 % of the three-number column at D 30 to 60;
M 65 to D 60 or so, 81 to 97 by D 30; J up to about 900.

Scored (07:21 UTC): to D 120 as forecast (+0.002 above the plain law). D 109 to 85 went to other roots: my predictor dropped high powers in float64
re-expansion to a larger a. Points below D 120 voided (walk12/void_r1), predictor made exact, acceptance 0.2 %.

## Walk from D 120 again (written 07:22 UTC)
Forecast: D 100 at 1.4722 +- 0.001 (the plain law plus 0.0021, as stored solution 11 has there); D 60 at 1.853; D 30 at 2.92 to 2.97; 15 to 60 min.

Scored (08:37 UTC): D 100 1.471530 (forecast 1.4722 +- 0.001, met); D 60 1.846902 (1.853, 0.3 % low); D 30 2.917225 (2.92 to 2.97, below the range by
0.1 %); 76 min from 07:22 against 15 to 60.  Laws at D 30: plain 2.959175 (off -1.4 %), three numbers 2.918919 (off -0.06 %).

## Series walk D 29 to 24 on 4 threads (written 08:40 UTC)
Forecast: J 1100 at 29 to about 2000 at 24, M 89 to 105; 10 to 40 min a point, 2 to 4 h; under 3 GB.  Periods within 0.1 % of the three-number law
read at each D: 27: 3.184, 25: 3.407, 24: 3.536.

## Chain solve at D 30, 97:2x50+78:1.6:auto:n1:0.2, --exact, 5 threads (written 08:40 UTC)
Forecast: solved, period within 1e-6 of the series 2.917225000; 10 to 30 min; peak under 9 GB.

Scored (09:03 UTC): chain D 30 MISSED: 2.917533307, 3.1e-4 above the series, with the cone warning; 25 min, 6.6 GB. Not solved. The cone exponent there
is 39.9 (chain/exponent.log); the note's solves used up to about 35.

## Chain known case: solution 11 D 25, 105:2x50+82:1.6:0.177:n1:0.2 from walk11's D 25 state, 5 threads (written 09:08 UTC)
Forecast: 3.2795316703 within 1e-8 of the stored chain row; 15 to 30 min; peak under 11 GB.

Scored (09:20 UTC): chain known case met: 3.2795316703182 against stored 3.2795316703161 (2e-12); 795 s, 8.0 GB.

## Chain D 30 on a finer cone, 97:2x50+94:1.6:auto:n1:0.2, 5 threads (written 09:20 UTC, as the run started)
Forecast: within 1e-6 of the series 2.917225000, cone ratio below 0.1; 20 to 40 min; under 12 GB.
2027-01-01 09:22
(the time above) Series walk again from D 28 with --tol=1e-6 --no-a on 4 threads: D 29 came in at 2.998999837 (835 s for its last pass).  Forecast: D 28
3.087, D 27 3.183, 15 to 45 min a point.

--tol=1e-6 was a mistake: the solver's own bar is |R| 1e-12, and a last step of 8e-7 ends at 7.8e-12, so D 28 wrote nothing (walk12/solver.log).  Back to
1e-7 at D 28.4906.
09:51 series walk stopped: CPU load 100 %, so 6 threads only, and the chain solve holds 5

10:32 Scored: chain D 30 on 2x50+94 met: 2.9172250132557, 1.4e-8 from the series, ratio 0.19; but 20 steps and 3963 s, against 20 to 40 min.

## Chain D 27, 105:2x50+94, predicted start (series 32.9677, 32, 29 and chain 30), 4 threads (written 10:32 UTC)
Forecast: period 3.184723109240129 (the series walk's polynomial) within 1e-5; 45 to 90 min; under 13 GB.
## Series walk 28.4906, 28, 27, 26 on 2 threads, beside it (written 10:32 UTC)
Forecast: D 27 from the series within 1e-6 of the chain's; 1 to 2 h to D 27.

10:52 Chain D 27 from the predicted start stopped at step 3 (damping 0.27, period 3.1769 against the series' 3.1847): the predictor used series states
put on the grid, whose light cone is only good to about 1e-5.  Not solved.

## Chain D 28.4906 from its series state, 105:2x50+94, 2 threads (written 10:52 UTC)
Forecast: 3.043319921 within 1e-6 of the series; 20 steps as at D 30, 60 to 100 min; under 13 GB.

11:12 Chain D 28.4906 stopped after 2 steps (periods 3.043325 and 3.043306 against the series' 3.043320, steps not shrinking).  The chain will start
at D 25 and below, where the cone exponent is 37 or less; the series goes there first.
## Series walk 27, 26, 25, 24 on 6 threads (written 11:12 UTC)
Forecast: 3.185, 3.31, 3.46 at D 27, 26, 25 (within 0.2 %); 15 to 40 min a point; J to 1700.

## Cone steps on the series state of D 28.4906, 105:2x50+94, 1 thread, 45 steps (written 11:33 UTC)
Forecast: cone residual from about 1e-5 to below 1e-14, as for solution 15; under 9 min.

11:52 Scored: cone steps took the D 28.4906 state's cone to 1.2e-14 in 9.5 min (forecast met); D 27: 1.3e-13 after 40 steps.  Series D 27
3.184722383519 (forecast 3.185; prediction 3.184723109, met).

## Chain D 27 from the series state with its cone stepped, 105:2x50+94, 4 threads (written 11:52 UTC)
Forecast: 3.184722384 within 1e-6; first Newton step under 1e-5, solved in at most 8 steps; 20 to 50 min.

12:21 Scored: chain D 27 3.1847223581 against series 3.1847223835 (2.5e-8), met; 11 steps and 1754 s (forecast 8 steps at most, 20 to 50 min).
The cone ratio was 120: 94 cone points are too few at D 27.

## Chain D 27 on 105:2x56+106 from the 2x50+94 solution, 4 threads (written 12:21 UTC)
Forecast: within 1e-7 of 3.184722384, cone ratio below 1; at most 8 steps, 20 to 40 min; under 15 GB.

12:45 Scored: D 27 on 2x56+106 3.1847223780562, 5.5e-9 from the series, ratio 0.44, 399 s, 11.0 GB (forecast met).  At --tol=1e-9 it circles at
1e-8; tol 1e-7 from here on (the bar is 1e-6).

## Chain D 28.4906 from its stepped series state, 105:2x56+106, 4 threads (written 12:45 UTC)
Forecast: 3.043319921 within 1e-7, ratio below 1, 5 to 15 min.

13:02 Scored: D 28.4906 3.0433199206892, 1.1e-11 from the series, 403 s (met), ratio 3.7 (not below 1).

## Chain D 25.5 from the prediction of D 30, 28.4906, 27, 105:2x56+106, 4 threads (written 13:02 UTC)
Forecast: 3.347590190189294 within 1e-6 (the series walk's polynomial from D above 27); start off below 1e-4; 2 factorizations, 10 to 20 min.

13:22 Scored: series D 26 3.290741236742 (forecast 3.31, 0.6 % low).  Chain D 25.5 from the prediction NOT SOLVED: first step 7.9e-2, then 1.6 and
4.8; stopped.  Extrapolating the light cone over 1.5 in D is too far.  77 GB free now, so up to 45 GB and 9 threads.

## Series D 25 and 24 on 5 threads; cone steps at D 26 on 1 (written 13:22 UTC)
Forecast: D 25 3.41 to 3.46, 30 to 60 min; D 24 in 40 to 80 min more.  Cone of D 26 below 1e-12 in 40 steps, about 12 min.

13:33 Machine load 86 % mean, so 6 threads again: series 2, chain 4.
## Chain D 26 from its stepped series state, 105:2x56+106, 4 threads (written 13:33 UTC)
Forecast: 3.290741236742 within 1e-7, cone ratio below 1, 6 to 12 min.

13:39 Scored: chain D 26 3.2907412367061, 3.6e-11 from the series, 349 s, 11.0 GB, ratio 0.96 (met).
## Chain D 25 from the prediction of D 28.4906, 27, 26, 105:2x56+106, 4 threads (written 13:39 UTC)
Forecast: 3.425 within 0.5 % (series walk not there yet); first step under 1e-2, at most 5 steps, 15 to 30 min.  Stop if the first step is above 2e-2.

13:45 Scored: chain D 25 from the prediction: first step 3.15e-2, over the stop of 2e-2 (missed); stopped.
## Chain D 25.5 from the prediction of D 28.4906, 27, 26, 105:2x56+106, 4 threads (written 13:45 UTC)
Forecast: 3.346 within 0.3 %; first step under 1e-2, at most 5 steps, 15 to 30 min.  Stop if the first step is above 2e-2.

13:56 Scored: chain D 25.5 from the prediction: steps 2.5e-2 then 0.81, diverged (missed); stopped.  At these D a start predicted from chain states
does not hold; each chain solve takes the series state of its own D.
## Cone steps (25) on the series state of D 25 (M 97 J 1420, not yet converged in J), then the chain, 4 threads (written 13:56 UTC)
Forecast: cone 2e-10 or below in 6 min; chain solved in at most 4 steps, cone ratio below 5, 10 to 25 min.

14:06 Scored: chain D 25 3.4072510354770, step 3e-9, 370 s, 11.0 GB, ratio 0.65 (met).  Series walk stopped in the checks of D 25.
## Series start at D 24, M 97 J 1420, 2 threads (written 14:06 UTC)
Forecast: 3.537 to 3.545 (three-number law 3.537233); 15 to 30 min.

14:08 Predicted start at D 25 against the solved state (pred_test.log): three states leave fields off by 2e-3 and a field residual of 0.17; the series
state left 4.5e-8.  Starts below come from series states.
## Chain D 25: M 121 on 2x56+106, then M 105 on 2x50+94, from the solved D 25 state, 4 threads (written 14:08 UTC)
Forecast: both within 1e-8 of 3.4072510354770; 7 to 10 min each; 15 GB at M 121.

14:26 Scored: chain D 25 checks NOT met: M 121 converged at 3.4072773596635 against 3.4072510354770 on M 105 (2.6e-5).  Both stopped at the first
step below --tol=1e-6 with residuals 3e-13 and 3e-18 (floor 3e-58): not converged.  Chain values so far (D 25 to 28.4906) started at series states and moved little;
they do not confirm the series.  Series at D 25: J 1420 3.407251035, J 1600 3.407245834; M 89 to 97 -2.6e-6.
## Chain D 25 M 105 2x56+106 from its 1e-6 solution at the default --tol (1e-14), 4 threads (written 14:26 UTC)
Forecast: period settles within 1e-7 by 12 steps, residual below 1e-22, near 3.407246; 30 to 60 min.

15:15 Scored: chain D 25 at the default tolerance settles at 3.407245705 (within 1e-9) from step 9 on, after a false rest at 3.4072570283 (steps 2 to 4,
chord steps) (met: forecast 3.407246).  Four-state predicted start at D 25 (pred_test4.log): fields 3.5e-4, w 6.6e-6 (three states: 2.0e-3, 5.1e-5).

15:31 Scored: D 25 run ended at 3.4072457053301 (16 steps, residual 2e-17, ratio 13).  Series D 24 M 97 J 1420 still running after 80 min (forecast
15 to 30 min: missed).
## Chain D 24 from the prediction of D 30, 28.4906, 27, 26, 25, 105:2x56+106, 4 threads, 12 steps (written 15:31 UTC)
Forecast: 3.5372 within 0.1 % (three-number law 3.537233); first step under 2e-3; period settles within 1e-8 by step 12; 45 to 70 min.  Stop if the first step is
above 2e-2.

15:36 Scored: series D 24 M 97 J 1420 did not converge in 20 iterations (5124 s, |R| near 2e-3, period wandering near 3.534); the forecast missed.
Chain D 24: first step 3.4e-3 (forecast under 2e-3, missed; under the stop of 2e-2).

15:42 Chain D 24 from the five-state prediction diverged (steps 3.4e-3, 0.43; exit 1): missed.
## Series predictor's own state at D 24 (M 97 J 1600, from D 28 to 25), 25 cone steps on 105:2x56+106, then the chain, 4 threads (written 15:42 UTC)
Forecast: field residual of the grid state 1e-4 or less; chain first step under 5e-4, solved in 12 steps near 3.537; 60 min.

15:47 Series predictor's state at D 24 on the grid: field residual 0.89 (forecast 1e-4 or less: missed); not solved with.  Polynomials in 1/(D-2)
through the solved points nearest D 25 (extrap.log): D 20 4.2155 to 4.2177 (4 to 8 points) (forecast 4.2178).  Load 27 % without my jobs: chain on 6 threads.
## Chain D 24.75 from the prediction of D 30, 28.4906, 27, 26, 25, 105:2x56+106, 6 threads, 12 steps (written 15:47 UTC)
Forecast: 3.4388 within 2e-4; first step under 5e-4; settles within 1e-8; 30 to 60 min.  Stop if the first step is above 1.5e-3 or the second above 5e-2.

16:16 Scored: chain D 24.75 on 2x56+106 wandered (1.8e-2 per fresh factorization, 6 steps), stopped: missed.  Weakest singular value reported between
8e-47 and 1e-54; residual floor 3e-58.
## D 24.75 again on 105:2x50+94 (fewer points at the light cone), same start states, 6 threads, 10 steps (written 16:16 UTC)
Hypothesis: 106 points at the cone put the weakest singular value below what quad-double resolves.  Forecast: weakest value 1e-48 or above, no jump above 1e-3 after
step 2, settles within 1e-7 near 3.4383; 40 min.  Stop if a step after the first is above 5e-3.

16:27 Scored: D 24.75 on 2x50+94 also wandered (1.9e-2, 2.6e-2), stopped; weakest value rose to 4e-45: the hypothesis did not hold.
## log_inputs.py solver on the converged D 25 state, 6 threads (written 16:27 UTC)
Forecast: the three known vectors come back within 1e-3 (the tables' bar); 8 min.  If not, the linear solve is what wanders.

16:32 Scored: known vectors come back within 1.2e-7 at D 25 (met).
## Series D 24, M 97 J 1800, 5 threads (written 16:32 UTC)
Forecast: converges (J 1420 was short) to 3.5359 within 3e-4; 30 to 60 min.
## Chain D 24.75 on 2x56+106 again with 16 steps, 4 threads (written 16:32 UTC)
Forecast: settles within 1e-7 by step 16 near 3.4389 (chance 1 in 2); 75 min.

17:33 Scored: series D 24 M 97 J 1800 converged to another root, 3.676033209911 (2812 s): solution 13 by its period (three-number law 3.675043),
not solution 12 (missed).  The state is kept as s13cand.  Chain D 24.75 with 16 steps stopped after 10: no settling, 3.4353 to 3.4420 (missed).
## Series D 24.5, M 97 J 1700, predictor cut above power 1400, 8 threads (written 17:33 UTC)
Forecast: converges to 3.4700 within 2e-3 (solution 12; solution 13 would be near 3.61); 30 to 45 min.

18:03 Scored: series D 24.5 3.469921186101 in 604 s (forecast 3.4700, met; 30 to 45 min, much faster), 2.0e-7 off the predictor.
## Series D 24, M 97 J 1800, predictor from D 24.5, 25, 26, 27 cut above 1400, 8 threads (written 18:03 UTC)
Forecast: 3.535847 within 1e-5; 15 to 25 min.

18:13 Scored: series D 24 3.535846665048 in 537 s, 1.1e-7 off the predictor (met, faster).
## Series D 23, 22, 21, 20 in turn, M 97, J 2000, 2200, 2400, 2600, 8 threads (written 18:13 UTC)
Forecast: 3.67849, 3.83757, 4.01601, 4.21749 (extrapolation from D 25 and up), each within 5e-5; 12, 16, 20, 25 min.  Stop if a root is more than 1e-3 off
its prediction.

20:12 Scored: D 23 3.678495919762, D 22 3.837581372961, D 21 4.016087639526 (forecasts 3.67849, 3.83757, 4.01601 within 5e-5: D 23 and 22 met,
D 21 off by 8e-5; 17, 18, 17 min).  D 20 NOT met: after 66 min a root at 4.139731591293, 7.8e-2 below: not solution 12 (kept as other_D20).
## Series D 20 again, M 97 J 2600, double-double steps from the predictor (no float64 stage), 8 threads (written 20:12 UTC)
Forecast: first step below 1e-3, converges in 3 to 6 steps to 4.2176 within 5e-4; 30 to 60 min.

21:03 Scored: series D 20 without the float64 stage leapt too (step 1.08 from |R| 1e-6 at its third step), stopped: missed.  The series does not reach D 20
in double-double; the chain takes it from the solved series states.
## Cone steps on the series states of D 21, 22, 23, 24, 24.5, 25, 105:2x56+106, six at once, one thread each (written 21:03 UTC)
Forecast: each cone below 1e-10, field residual below 1e-9; 10 min.

21:14 Scored: the six grid states have field residuals 1.6e-11 to 5.0e-11 (met).  D 21 predicted from five of them: w +1.4e-5, field residual
3.2e-3 (pred_test5.log); three states: -4.6e-5, 0.23.
## Chain D 20 from the prediction of the series states of D 21, 22, 23, 24, 24.5, 25, 105:2x56+106, 6 threads, 14 steps (written 21:14 UTC)
Forecast: first step below 3e-3; settles within 1e-6 near 4.2175 by step 14 (chance 1 in 2, after the D 24.75 runs); 90 min.

21:34 Scored: chain D 20 from six states: first step 3.8e-2 (forecast below 3e-3: missed), then 1.5e-2, 6.0e-2, periods 4.2155, 4.2153, 4.2165; stopped.
## Chain D 20.5 from the same six states, 105:2x56+106, 6 threads, 12 steps (written 21:34 UTC)
Forecast: first step below 1.2e-2; settles within 1e-6 near 4.113 by step 12 (chance 2 in 3); 60 min.

22:04 Extrapolations (extrap2.log): D 21 from D >= 22 gives 4.016052 to 4.016055, the solve 4.016088: the D 21 solve looks 3.5e-5 off.
## Series D 21 at J 2700 (M 97), from its state, double-double steps, 3 threads (written 22:04 UTC)
Forecast: 4.016053 within 1e-5 (the J 2400 solve was short of powers); 40 to 70 min.

22:15 Scored: chain D 20.5 NOT solved: diverged at step 8 (0.81), periods 4.1115 to 4.1142 before that (missed).
## Series D 20 at J 3400, M 97, double-double steps, predictor from D 21 to 24 cut above 1900, 6 threads (written 22:15 UTC)
Hypothesis: J 2600 was too few powers, as J 1420 was at D 24.  Forecast: converges to 4.2176 within 2e-4; 1.5 to 2.5 h; about 7 GB.

23:30 Scored: D 21 at J 2700 4.016045202503, -4.2e-5 from J 2400 (forecast 4.016053 within 1e-5: met within 1e-5, just; 5169 s).
## Series D 21 at M 105, J 2700, from the J 2700 state, 3 threads (written 23:30 UTC)
Forecast: moves by less than 2e-5; 90 to 120 min.

00:38 Scored: D 20 at J 3400 solved, 4.217542346722 (forecast 4.2176 within 2e-4: met; 8535 s, slower than 1.5 to 2.5 h by a little).
D 21 at M 105, J 2700 4.016060004051, +1.5e-5 from M 97 (forecast below 2e-5: met).
## Checks of D 20 from the J 3400 state, three at once, 2 threads each: J 3800; M 105; start moved by 1e-5 (written 00:38 UTC)
Forecast: J 3800 moves by -1e-5 to +1e-6; M 105 by less than 3e-5; the moved start returns within 1e-9.  3 to 5 h; 20 GB.

03:09 Scored: D 20 moved start returns (difference 0.0, control exit 1): met.  D 20 at M 105 4.217616809754, +7.4e-5 from M 97
(forecast below 3e-5: missed).  J 3800 not yet ended.
## D 20 at M 113, J 3400, from the M 105 state, 4 threads (written 03:09 UTC)
Forecast: moves by +1e-5 to +3e-5; 2 to 3 h; 9 GB.

03:13 Scored: D 20 at J 3800 4.217542346324, -4.0e-10 from J 3400 (forecast -1e-5 to +1e-6: met).  J is not the limit.
## D 20 at M 89, J 3400, from the M 97 state, 2 threads, to see how fast the steps in M shrink (written 03:13 UTC)
Forecast: 4.2172 to 4.2175, that is 1.5 to 4 times the step from 97 to 105; 2 h; 6 GB.

04:13 Scored: D 20 at M 113 4.217615711143, -1.1e-6 from M 105 (forecast +1e-5 to +3e-5: missed, the step is 10 to 30 times smaller and negative).
## D 20 at M 121, J 3400, from the M 113 state, 4 threads (written 04:13 UTC)
Forecast: moves by less than 3e-7; 1 to 1.5 h; 10 GB.

04:52 Scored: D 20 at M 89 4.217638787949, +9.6e-5 from M 97 (forecast 4.2172 to 4.2175: missed; the error swings with M).
## D 22 at M 105, J 2200, from the M 97 state, 2 threads (written 04:52 UTC)
Forecast: moves by 1e-6 to 2e-5; 1 h; 5 GB.

05:19 Scored: D 20 at M 121 4.217615688664, -2.2e-8 from M 113 (forecast below 3e-7: met; 3912 s).
## D 20 at M 121: J 3800 from the M 121 state, then the start moved by 1e-5, 4 threads, one after the other (written 05:19 UTC)
Forecast: J moves by less than 1e-8; the moved start returns within 1e-9; 1 to 1.5 h each; 11 GB.

05:33 Scored: D 22 at M 105 3.837583805554, +2.4e-6 from M 97 (forecast 1e-6 to 2e-5: met; 2444 s).
## D 21 at M 105, J 3000, from the M 105, J 2700 state, 2 threads (written 05:33 UTC)
Forecast: moves by less than 2e-6; 1.5 h; 7 GB.

06:51 Scored: D 21 at M 105, J 3000 4.016059976809, -2.7e-8 from J 2700 (forecast below 2e-6: met; 4610 s).
## D 21 at M 113, J 3000, from the J 3000 state, 2 threads, detached (written 06:51 UTC)
Forecast: moves by less than 1e-6; 1.5 h; 7 GB.
