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
