# Forecast for the second round (#1331, after the homogeneous-collapse finding)

Written 2027-01-01 before any run of this round; scored in REPORT2.md.

| item | forecast |
|---|---|
| step 3: horizon side of the solution 2 circle near the threshold, re-read with its own end point T*: a half period within 3 % of 1.7227 | no (75 %): the run leaves solution 2 along mode 2, untuned, so it is not on solution 1's stable set |
| step 3: extrema of the center's field after the last one of solution 2, before the horizon | at most 1 (range 0 to 2) |
| step 4 control: solution 1, b = 1e-2, re-read with T* fitted from its extrema | half period within 3 % of 1.7227, 5 to 6 half periods in all (the fixed frame shows 5.5 of them before its cut at s 9.5) |
| step 4 control: the fitted T* differs from the frame's end point by | about b times the shift eigenvector's size, order 1e-3 of tau (0.38 for solution 1), sign set by the side |
| step 2: end clock of the bisection in the strength against b, solution 2 | flat in b (4.6 to 4.9 up to b = 6e-3, as found); no maximum |
| step 2: oscillation of half period 1.7227 before the end of the border runs of solution 2 | none (70 %) |
| step 2: same, if it exists, how many half periods | 1 to 2 |
| step 5: modes left at each stage | see the table of the note; the state expected after the first tuned number is solution 2's neighbor along modes 2 and 3 and the shift |

## Addendum, 2027-01-01 02:35 UTC, before the x2 runs (scored in REPORT2.md)

The strength bisection reaches the double limit (bracket 1.7e-16) but the runs leave solution 2 after 2 to 2.5 half periods at most. The
leave time is set by the untuned modes: mode 1's leak of 1e-16 grows at 2.877, mode 2's content from the plain solve (about 1e-11)
at 1.761, so both reach order 1 at about s 10. With mode 2 put in on purpose (x2 = +-1e-4) the tuning of x1 to 1e-16 is enough for the
orbit to leave along mode 2 (leak ratio about 1e-16 x2^-1.63 = 3e-10). Runs: x2 = +1e-4 and -1e-4, b in {0, +-1e-4, +-1e-3, 3e-4}, strength
bisected each time.

| item | forecast |
|---|---|
| the tuned runs leave solution 2 later than s 10 (dwell beyond 2.5 half periods of 3.85) | yes for every b (85 %), dwell 3 to 3.5 half periods |
| an oscillation of half period 1.7227 (3 %) after the last extremum of solution 2, at any b | no (65 %) |
| if it exists: how many half periods | 1 to 2 |
| the end of the run | horizon with least |grad r|^2 ending below 0.75, slope of the field at the center over the last 1 in s between 0.2 and 0.45 (the homogeneous collapse) for the x2 of one sign; the other sign disperses earlier |

## Addendum 2, 02:41 UTC (after x2 = +1e-4 and -1e-4 at b = 0, ±1e-4, 3e-4, ±1e-3 were read; written before the wider b scan)

Seen: x2 = +1e-4 leaves solution 2 after 1.5 half periods (s_end 5.78, every b) and ends on a central horizon (tail slope -6); x2 = -1e-4 stays on the
homogeneous collapse (slope -0.4085, g 0.749) from s 11 to s 18.7-23.7, no oscillation of half period 1.7227.
Scan: x2 = -1e-4, b = -6e-3, -3e-3, -2e-3, -1.5e-3, -7e-4, -5e-4 (same bisection).
- The end of the homogeneous collapse (s_end of the horizon side) is longest at some b* between -6e-3 and -5e-4 (70%); it is then at least 3 s later than at b = 0 (65%).
- s_end of the horizon and dispersal sides scatter by 2 s at the same b (as at b = 0: 18.7 and 22.4), so b* is found to a factor 2 at best.
- An oscillation of half period 1.7227 before the homogeneous collapse: none at any b (80%).
- The stretch on the homogeneous collapse keeps slope -0.4085 +- 0.005 and g 0.749 +- 0.005 for at least 5 s at every b (85%).

## Addendum 3, 02:47 UTC (written before the search in x2; b = 0, x1 bisected at every x2)

Seen at b = 0: x2 = -1e-4 stays on the homogeneous collapse (stretch s 10.5 to 15-17); x2 = +1e-4 ends on a central horizon at s 5.78. Class N has a
homogeneous stretch (clock --expect_hom), class P has none. Search: six x2 per round inside the bracket [-1e-4, 1e-4], ten rounds, class of the horizon side.
- The class changes once inside the bracket (85%); x2* is below 1e-8 in size (65%), since the plain solve leaves about 1e-11 of mode 2 in the start.
- The runs nearest x2* stay near solution 2 no longer than 3 half periods (at most 4 extrema of solution 2's ±2.9 kind, 80%) and end later than s 10 (60%).
- No oscillation of half period 1.7227 in any of them (80%), and no third kind of end (neither of the two classes) (70%).

## Addendum 4 (2027-01-01 04:00 UTC), after the x2 search

The search ended with class N for every x2 <= -2.65e-5, class P runs among them only as shorter stretches (x2 = -3.44e-5, 16 runs
of 15.8 to 17.5 in s_end with slope -0.395), so the class of the search is not a change of kind. The change of kind is between
x2 = -2.6e-5 (2 extrema, slope -0.40) and -1.4e-5 (3 extrema, third -3.40, slope +0.42). Scan of six x2 in that interval at b = 0:
- The end goes from slope -0.40 to a run with three extrema in one interval narrower than 6e-6 (70%).
- The largest s_end in the scan is at the change, not at either end (40%).
- No half period of 1.7227 (85%).
- A third kind of end (neither slope -0.40, +0.42 nor central horizon with slope below -3) in some run (25%).

## Scored, Addendum 4 (04:08 UTC), and Addendum 5

The scan x2 = -2.5e-5 to -1.5e-5 gave (`cascade_aim_x2scan.csv`): 2 extrema and slope -0.40 (lo) at -2.5e-5 and -2.2e-5; -2.0e-5 slope
-0.47; -1.8e-5 lo slope -0.73, hi 3 extrema (third -4.92) slope +0.28; -1.65e-5 and -1.5e-5 three extrema (third -4.1, -3.6) slope +0.40.
One change of the sign of the end, inside (-2.0e-5, -1.65e-5): right (70%). Largest s_end at the change: no (21.1 at -1.5e-5, 17.9 at -2.5e-5): wrong
(40%). No half period 1.7227: to be read. Third kind of end: the slope -0.73 run (not within 0.03 of 0.40 and not below -3): right (25%).

Addendum 5 (04:10): scan of x2 = -1.95e-5, -1.9e-5, -1.85e-5, -1.78e-5, -1.75e-5, -1.7e-5.
- The two sides of x1 end with opposite signs of the slope at some x2 in the scan (60%).
- The largest number of extrema in the scan is 3, none has 4 (75%).
- At least one run stays on solution 2 for 3 or more half periods (third extremum within 2.5 to 3.3 in size) (25%).
- No half period 1.7227 in any (85%).
