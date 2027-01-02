# Solution 3 at D = 4 past the cone: written before the run (2027-01-02 05:10 UTC by the clock)

Start: my solution 2 (x2d.pkl), its rate on the cone bent to the stored rate of solution 3 (solver/newmath/cone_waves.csv, half period 5.66248617). So the
stored solution is the START. It is a check with the answer in hand.

What I expect if the stored solution is analytic at the cone
- Delta = 11.32497 (stored 11.324972345), to 1e-5 or better on the finest grid, W/w-1 = -0.111 percent, p = Delta/(2W) = 4.30.
- The same Delta for outer edges 1.10 and 1.20 and two resolutions; changes shrink with resolution.
- From a start with the period moved by 0.1 percent (0.0113) Newton returns to the same value.
- Size of the rejected part at the outer edge: 0.1^4.3 = 5e-5, 0.2^4.3 = 1e-3 of its amplitude, far above double precision: so the test can decide.
- Conditioning: smallest singular value above 1e-10 or so; with Newton residual 1e-12 that gives periods to 1e-3 at worst and 1e-6 likely.

What counts as failure
- F1: Delta moves by more than 1e-3 between edges 1.10 and 1.20, or does not settle when the grid is refined.
- F2: it settles at another value than 11.32497 (off by more than ten times my own grid change): then the stored solution is not analytic, or mine is false.
- F3: the moved start goes to another solution.
- F4: no convergence on any extended grid within the hour: then I report the sizes tried and the smallest singular value.
- Also a failure: last coefficients in y (radial) or in tau that do not fall below 1e-7 of the largest: then the digits are not earned.
Limits: at most 4 processes, nice 10, 8 GB, about one hour.

## 05:13 UTC, after the coordinator's second message (ratio last coefficients / smallest singular value), before the numbers below
The first try of bend3.py failed at its start: the [0,1] cone solver with 96 points does not hold solution 2 (residual grows from 0.16).
First result of sig.py: at solution 2 on 28 x 91 points my ratio is 2 to 12 and the period scatters by 0.01. So I expect: ratio below 1 for solution 2 only from
about 120 points on, and for solution 3 a smallest singular value near or below 1e-12 and a ratio above 1 at every size that fits. Then no run is needed.

## 05:19 UTC, another way than planned
Bending the cone rate fails (finding the interior from the cone is ill-posed: a step of 4e-4 in the rate sends Newton away). New way, arc3.py: from my solution 2, period as
path parameter, a smooth source of width 0.25 at the cone, grid past the cone (1.1). The path with phase 90 degrees comes to Delta 11.22 with the source falling linearly to
zero near 11.44 on a coarse grid (28 x 85). The stored solution 3 is NOT used in this. Expected: the zero moves toward 11.325 on finer grids, if the ratio tail/sv allows.

## 05:26 UTC
Coarse grid (28 x 85, edge 1.1): zero of the source at 11.481, W/w-1 = -0.236 percent, but ratio tail/sv = 9e2 (tail 3e-8, sv 4e-11): not determined, as the coordinator warned.
At solution 2 the tail falls 10 times per 15 points, sv only slowly. So for solution 3 I estimate ratio 1 near 150 points, sv about 1e-11 there; my residual floor is 1e-13
to 1e-12, so a period to about 1e-2 to 1e-3 relative to nothing better than that is what double precision could give. Test: whole paths from solution 2 on 36 x 113 (edge 1.2) and 36 x 131 (edge 1.3).
Expected zeros: closer to 11.325 than 11.48.

## 05:33 UTC, correction
"Ill-posed" above was wrong as the reason: the column rate of cone_waves.csv is dphi/dln r, without the sqrt2 of Eq. (2) (its slope at the zero is 1.2265 = sqrt3/sqrt2).
My start rate was too small by sqrt2. Repeated with the right factor. The fine path with the source passes Delta 11.3 at W/w-1 = -0.23 percent with a source that
does not vanish: that branch is not solution 3, and the coarse "zero" at 11.48 was false.

## 05:38 UTC
With the right factor the bend from my solution 2 to the stored cone rate of solution 3 works (grids 24 x 73 and 24 x 81). Damped least squares on [0,1] (24 x 81): residual 1.3e-7,
Delta 11.32541, W/w-1 = -0.1112 percent, smallest singular value 2e-11: so there it only repeats its start. The test is the grid past the cone, next.

## 05:43 UTC
Past the cone, 32 x 107: least squares settles at residual 3e-8 (edge 1.1) and 1.4e-7 (edge 1.2), Delta 11.32494 and 11.32487; with the period of the start moved by 0.0113 it
comes back to 11.32527. Ratio tail/sv still 1.5e3 and 1.3e2 (tail 2e-8, sv 1.4e-11 and 1.6e-10), so these periods are not yet determined. Now 141 to 161 points.
A stronger moved start: the whole rate on the cone stretched by 0.1 percent, not only the number Delta.

## 05:46 UTC
38 x 141, edge 1.18: smallest singular value 5e-12, 16 of them below 1e-8; residual stuck at 3.5e-8, tail 5e-9; plain Newton asks for steps of order 1 and wanders off.
Along the weakest direction Delta moves by 0.023/5e-12 = 4.5e9 per unit of residual. So an error of 1e-3 in Delta needs truncation and rounding below 2e-13, 1e-5 needs 2e-15.
Last test: least squares with the period HELD 0.1 percent off. If the residual is no larger there, my grids do not determine the period.

## 05:49 UTC, the deciding test
32 x 107, edge 1.2, period HELD at 11.33617 and 11.31357 (+-0.1 percent): residual 1.32e-7 and 1.11e-7, against 1.36e-7 with the period free at 11.32487. No difference: the period is not
determined. This is failure F4/F2-undecided of my list. Control, now: the same test at solution 2. Expected there: held 0.1 percent off, the residual stays at least 10 times
above the 1e-12 that the free solve reaches, and after release the period returns to 7.696.

Ended 05:50 UTC by the clock; the times of the headings above are estimates, good to a few minutes. Result: SOL3_RESULT.md (not decided in double precision).
