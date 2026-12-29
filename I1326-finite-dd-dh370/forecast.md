# Forecasts (written before the runs; scored in REPORT.md)

## Pilot, written 2026-12-29 04:40 UTC

Block (J 100, M 33), solution 5 D 49.7935, N = 6868.

| quantity | forecast |
|---|---|
| build, 4 processes | 1170 s cpu (chunk 0 alone took 269 s), about 5 min wall |
| one factorization, keep=False | 20 s, 0.2 GB |
| one factorization, keep=True | 20 s, 0.75 GB |
| Newton from an Arnoldi start | 2 to 3 factorizations per root |
| both known modes within 1e-3 of 0 and 1 | yes (float64 at the same block: 0.39) |
| growing modes | 9, winding 11 |

## Scoring of the pilot, 04:48 UTC

| quantity | forecast | measured |
|---|---|---|
| build (J 100, M 33), 4 procs | 1170 s cpu, 5 min wall | 1638 s cpu, 443 s wall |
| Arnoldi from 6 shifts, 5 procs | - | 36 s |
| spectrum (Arnoldi + Newton + mirror), 5 procs | - | 127 s |
| known modes within 1e-3 | yes | NO: 0.39 and 0.74 off, the same as float64 |

The double-double block gives the float64 error at (J 100, M 33): rounding is not the limit there, the truncation is.
Next: (J 160, M 25), then (J 140, M 41).

## Forecast, 04:50 UTC: (J 160, M 25), solution 5 D 49.7935

| quantity | forecast |
|---|---|
| build, 5 procs | 12 min wall (cost about that of J 100, M 33 scaled by no^3 J^2: 1.1x) |
| known modes within 1e-3 | 50% |
| growing modes | 9 plus the 2 known |

## Scoring, 05:02 UTC: (J 160, M 25), solution 5 D 49.7935

| quantity | forecast | measured |
|---|---|---|
| build, 5 procs | 12 min wall | 711 s wall, 3196 s cpu |
| known modes within 1e-3 | 50% | yes: 2.1e-4 (0), 2.9e-4 (1) |
| roots in the window | 11 | 11 (real 1.5947, pairs 2.00396 +- 0.27215i, ...) |
| spectrum, 5 procs | 2 min | 136 s |

## Forecast, 05:03 UTC: winding of (J 160, M 25) at step 0.25, 5 procs

About 125 points of 23 s each over 5 procs: 10 min wall. Result: winding 11.0000 (list length 11), worst phase step below 0.8.
Then the block (J 200, M 25): build 20 min wall, lists of A and B agree to 1e-3.

## 05:20 UTC: the first winding (-7 against 11) was aliased

The phase of det(A + lam) turns by 61 rad per unit along Re 6.5 at (J 160, M 25) (measured: rate_probe.py, constant to 4 digits), from the eigenvalues far outside. A step of 0.25 turns it 15 rad, so a halving rule on the wrapped step cannot see it. The sampler now unwraps by the slope of the steps before and halves an interval that misses the prediction by more than 0.8.
Forecast, winding at (J 160, M 25), steps 0.5 and 0.25, 5 procs: 12 min wall, winding +11.0000 at both.
Forecast, the solution 4 checks (J 110, M 33) at D 38.9488 and D 30.5369: build 8 min wall each, spectrum 3 min each, every reference rate within 2e-3 (float64's own known-mode error there is 5e-5 to 1e-3).

## Forecast written 05:21 UTC, before the runs at D 43 and below (solution 5)

First pair at D 49.7935, block (J 160, M 25): 2.003962 +- 0.272152i, so s = Im^2 = 0.07407. (Both known modes within 2.9e-4.)
If s is linear in D (a square-root meeting is, to first order), zero at D_m:

| D | s if D_m = 38.8 | s if D_m = 41.5 |
|---|---|---|
| 46.9096 | +0.0547 | +0.0482 |
| 46 | +0.0486 | +0.0402 |
| 43 | +0.0283 | +0.0134 |
| 40.5 | +0.0115 | -0.0089 (two real rates) |
| 38 | -0.0054 (two real) | -0.0313 |
| 35.5 | -0.0222 | -0.0536 |

My belief: 38.8 is more likely than 41.5 (60% to 25%, 15% neither) because the steps of the meetings of solutions 2 to 4 are even (6.47, 6.56). Solution 5 has 9 growing rates plus the two known (11 in all) at every D down to the meeting; the count does not change at a meeting (a pair becomes two real rates).
Cost per D: a build of (J 160, M 25) 12 min wall at 5 procs, a spectrum 3 min, so a D takes about 15 min for one block and 35 for two. Known modes within 1e-3 at (J 160, M 25): 70% at D 46, 50% at D 43, 30% at D 40.5 and below (more harmonics and powers are needed toward low D, notes/MODES_FINITE_D.md section 3).

## Scoring, 05:24 UTC: winding at (J 160, M 25), solution 5 D 49.7935

| quantity | forecast | measured |
|---|---|---|
| winding at step 0.5 and 0.25 | +11.0000 both | +11.000000 (69 points), +11.000000 (140 points) |
| wall time | 12 min | 189 s + 187 s |
| first sampler (halving on the wrapped step) | - | -7.0 at 159 points: aliased, replaced |

## Scoring, 06:30 UTC: solution 5 at (J 160, M 25)

| D | forecast (known modes) | measured known modes | first pair | s | forecast s (38.8 / 41.5) |
|---|---|---|---|---|---|
| 40.5 | 30% within 1e-3 | 4.3e-4, 7.0e-4: yes | 2.000929 +- 0.098086i | +0.00962 | +0.0115 / -0.0089 |
| 38 | 30% within 1e-3 | 5.7e-4, 9.4e-4: yes | real 2.076218 and 1.916025 | -0.00642 | -0.0054 / -0.0313 |

Both D have 11 roots (9 growing and the two known). 41.5 is out: D 40.5 is still a pair. Linear in s between D 40.5 and 38: zero at 39.0.
Run time per D: build 12 min, spectrum 2.5 min (forecast 15 min).

## Forecast, 06:59 UTC: rest of the queue (cap 10:15 UTC)

Order: windings of D 40.5, 43, 35.5 (step 0.5 and 0.25, about 7 min each, done 07:25); then solution 3 D 24.4812 and solution 4 term control, D 46.9096, D 46 with windings (about 70 min, done 08:35); then second blocks (J 200, M 25) at D 38, 40.5, 43, 35.5 (about 20 min each).
Expected: windings 11 at every D (80%); solution 3 control PASS (85%), term control FAIL (97%); second block moves the first pair by under 1e-3 (70%) and the meeting zero stays in 38.9 to 39.1 (65%). D 35.5 second block probably does not fit before the cap.

## Scoring and forecast, 08:55 UTC

Scored: windings 11 at step 0.5 and 0.25 at D 49.7935, 43, 40.5, 38, 35.5 and at step 0.5 at D 46.9096 and 46 (forecast 80%: held). Solution 3 control PASS, term control FAIL exit 1 (held). Spectrum at (J 200, M 25), D 38: 584 s (forecast 4 min: wrong); the rates agree with (J 160, M 25) to 1.1e-7, known modes off by 5.6e-4 and 9.4e-4 as before (forecast under 1e-3 move: held), so J is converged and M limits the known modes.
Forecast: second block (J 160, M 33) at D 38 then D 40.5 (build about 20 min, spectrum about 12 min each; D 40.5 may not finish before the cap). Expect known modes at M 33 below 1e-4 (60%), the first pair of D 38 moves by under 1e-3 (75%).
