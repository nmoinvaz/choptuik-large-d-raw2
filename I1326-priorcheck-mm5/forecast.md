# Forecasts, written before the runs (#1326 prior check)

Written 2027-01-01 01:30 UTC.

## What the list showed (points.csv)

- Only `--noise` solves have a prior: 91 points (64 of solution 3, all 27 of solution 4).
- 5 points of solution 3 (`--cut`) and 103 of solution 2 (plain Newton) have none: `--prior` is read and ignored there.
- A stored state exists for 106 points. 95 points of solution 2 have none.

## The test as run

One stage at the stored solve's last noise, from its stored state, other flags as stored. Printed error "by the rows" at
`--prior=1e-3` over the same at `--prior=1e-5`. Points without a prior get the same two runs: it asks whether the equations
and constraint rows fix the period at that state.

## Pilot (time and result)

| case | off from the flow program | ratio forecast | minutes, 6 threads |
|---|---|---|---|
| solution 5, D 6, 128 points | -1.0e-4 | about 100 (70 to 100): flagged | 2 runs, 10 each |
| solution 5, D 6.25, 96 points | -1.8e-8 | 10 to 100: flagged | 2 runs, 3 each |
| solution 4, D 4, 128 points | +1.4e-11 | about 1: passes | 2 runs, 6 each |
| solution 4, D 5, 128 points | 0 to 1e-13 | about 1: passes | 2 runs, 6 each |

Chance that the four are told apart: 0.6. The risk: the printed error of the two good cases also grows.

## Expected flagged (ratio above 10)

| set | points | tested | flagged, forecast | why |
|---|---|---|---|---|
| solution 4 | 27 | 27 | 5 | stored "by the rows" errors are 1e-10 to 2e-9, mostly a floor that the prior does not set; the high-D end (96 points) is softer |
| solution 3 | 69 | 69 | 5 | same floor near 1e-10 from D 3.5 up; the weakest are below D 3.05, where the equations are softest |
| solution 2 | 105 | 10 | 0 | printed errors 1e-24 to 1e-14, and another program agrees to 1e-14 where it has a value |

## Pilot, second setup (02:16 UTC)
One exact Jacobian per run, at the stored state. Two earlier setups are void (pilot_exact_void: full solve, too slow; pilot_f64_void: f64 factors, wrong moves).
Forecast: M 96 run 400 s, M 128 run 1100 s, 8 runs in about 1.9 h. D 6 ratio over 10, D 5 and D 4 under 3, D 6.25 unsure.

## The flow program against the stored RT points (written before any flow solve)

Pass criterion, fixed now: a stored point passes when |flow period - stored period| <= stored error + grid error.
- grid error at a point solved on two grids: |G2 - G1|, and the flow period quoted is G2's.
- grid error at a point solved on G1 only: the larger |G2 - G1| of the two nearest G2 points of the same walk (an estimate).
- a point with no stored error is judged against the grid error alone and marked.
- a point the walk does not reach is "not reached", neither passed nor failed.
G2 goes to every third point of a walk and to every point whose G1 difference exceeds its stated error.

Reach. Solution 3 down from D 4 to about D 3.05, up to D 8.5; the five points at D 17.6 to 25 only if time is left.
Solution 2 up to D 8 and down to about D 3.01. Both stop where the field near the cone or the center outgrows the grid.

Failures. Solution 3: 3 of the points reached (range 0 to 10), where the period is largest, D 3.05 to 3.5, or in the
high-D points without a prior. Its stated errors (1e-10, and 1.6e-8 below D 3.45) look wide enough elsewhere: at D 4
the flow differs by 4e-13. Solution 2: 2 (range 0 to 8), near D 3, where its stated errors (1e-15 to 1e-24) are below
what the flow's two grids resolve.

Time. About 1 CPU minute a Newton step on G1, 1 GB. The two walks together about 3 h on 6 threads, G2 about 2 h.

## Noise 1e-12 at known points (2027-01-01 03:07 UTC, before the runs)

Question: does a printed error that grows with --prior mark a wrong period? One exact Jacobian at each stored state, noise 1e-12, priors 1e-3 and 1e-5.
Forecast: ratio above 10 at all three (D 5 and D 4 of solution 4, right; D 6.25 of solution 5, off by 1.8e-8), since the stored noise-1e-12 stages
print errors near 1e-6 whatever the point. About 1.2 h in all on 3 threads.
