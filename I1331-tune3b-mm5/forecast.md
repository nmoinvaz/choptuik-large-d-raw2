## Forecast, second round

Written at 2027-01-01 19:30 UTC, before its runs.

The same data for all: H* + 0.0585 g0_10, which is 3.6 % off before tuning. One number is the strength p1. Two add the
amplitude of a Gaussian at 0.8 of width 0.50. Three add the amplitude of a Gaussian at 0.3 of width 0.20. The end point
is tuned each time. To first order the tuned data are 5.7 % off in all three cases. The guesses for one and two numbers
come from the parts of the data along the modes left untuned, e^(rate x s), scaled by the earlier runs.

| Question | Forecast |
| :-- | :-- |
| one number, best value | stays to s = 2.0 or less (0.5 half periods) |
| two numbers, best values | stays to s between 2.5 and 4.5 (0.65 to 1.2 half periods) |
| three numbers, tuned to stage 96 (s = 15.4) | stays to s = 18 or more (4.7 half periods or more) |
| three numbers, each factor 6.4e4 in p1 | one half period more, within 1 % |
| rate at which the one-number run leaves | between 1.11 and 1.76 |
| rate at which the two-number run leaves | 1.113 within 10 % |
| 25 % run, tuned to stage 72 | at least 3 half periods (chance 0.7) |
| another triple at 2.5 % (bumps 0.3/0.30 and 0.6/0.20) | reached, leaves at the same rates (chance 0.85) |
| what stops the Gaussian | the search (a secant step that stops updating), not a flat third direction (chance 0.5) |

## Change to the shapes, 2027-01-01 19:59 UTC, before any result of the comparison

The two added shapes are now g4_15 and g5_20, not g8_50 and g3_20. With g8_50 and g3_20 the solve failed even at a
shape of 0.005: the quadratic part of the response was larger than the linear one. The new sets are nested (strength;
+ g4_15; + g5_20) and share the data before tuning. To first order the tuned data are 5.7 %, 6.1 % and 12.3 % off, so
three numbers start from data farther from solution 2 than one and two, not at the same distance. The forecast's rows
stand as written.

## Second change to the shapes, 2027-01-01 20:49 UTC (before any result of one or two numbers with them)

The nested sets (strength; +g4_15; +g5_20) leave the tuned data 5.7, 6.1 and 12.3 % off to first order, which is not one
distance. New sets, each about 2.5 % off to first order, on the same data H* + 0.0585 g0_10:
one number: the height of g0_25 (2.4 %); two: strength and the height of g0_50 (2.45 %); three: strength, g5_20, g4_50
(2.4 %, the stored solve c1, tuned to stage 70). The forecast rows for one and two numbers stand as written.

## 2027-01-01 21:10 UTC: Gaussian, response measured afresh at every step (running)
Forecast: the full solve reaches eps -0.0045625 (the size the search failed at) with the smallest singular value of
the response still above 0.1: the search stopped it, not a flat direction. It fails before eps -0.01 (0.6).

## 2027-01-01 21:51 UTC: first scores
One number on the 2.4 % data leaves at s 2.245 (forecast 2.0 or less: a little above); two numbers at s 4.329 (forecast 2.5-4.5: held).
The Gaussian is solved to eps -0.033 by measuring the response at every step, so the forecast "fails before -0.01" is refuted.

## Before extending the three-number run (2027-01-02 00:06 UTC)
Stop at stage 72 was the end-point amplitude (5.07e-4 against tolerance 5e-4, rate 0.339). With tolerance 1e-2 the fastest mode is zeroed at
stages 72..120 without trouble, modes 1 and 2 need a Newton step from about stage 90, and the run stays within 0.1 to s of at least 18 (0.7).

## 2027-01-02 01:07 UTC: the comparison again at twice the size, before its runs
Same shapes and numbers, size 0.117, data about 4.8 % off (first order). One number leaves at s 2.25 or less; two at s 3.4 to 4.4; three, tuned to stage 60 (s = 9.6), at s 10 or more (chance of reaching it 0.9).
