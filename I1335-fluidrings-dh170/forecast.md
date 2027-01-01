# Forecast, written 2027-01-01 before any V(x) was computed (date -u 00:3x)

Setup: V = -xi^2/r^2 = q (1 - z^2) / z^2 on 0 < x < x_c (z = 1 at the light cone), q = a^2, z = a x / alpha.

Stage 1 (solve k = 1/3, D = 4 in float64): reproduce the repo's stored Evans-Coleman numbers
(solver/matter/data/fluid_css_ec_branch.csv style; kappa = 2.81055254883 stored) to at least 8 digits in z_s.
Time: minutes. Exponent 1/kappa = 0.3558019: taken from the stored collocation value unless cheap.

Stage 2: V is +infinity at the center (1/x^2) and 0 at the cone. My expectation: V falls monotonically,
NO level point, at k = 1/3, D = 4 (70% confident).
Why: the scalar case gets rings only because V levels off at a positive constant (kappa^2 - 1) n/(n-1) and ripples
about it (needs kappa^2 > 8/(10-D) = 4/3 at D = 4, rate above 1.155). Here V runs to zero at a finite x with no
plateau to ripple about. A single dip-hump pair is the alternative (30%), near the sonic point where the mass
function turns.

Stage 3: rays at rest on V agree with V's extrema; if none, the turns to leave are less than 1/2 on each
side (flat space gives exactly 1/4 turn per side, pi/2).

Stage 4: k = 0.01 .. 0.88: number of rings 0 for most k. Weak guess: rings may appear at small k, where the
near-dust region outside the sonic point has a steep mass growth. 40% that some k in the range has a pair.

Stage 5: no claim of observation.

## Stage 4 tracking, written before the chains ran (date -u 00:5x)
Tracking k from 1/3 up to 0.88 and down to 0.01 in steps of 0.01, a secant predictor and a narrow window in y.
Time: 6 to 15 s per k, so 15 min for the up chain and 15 to 40 min for the down chain (small k may need wider windows).
Result: the up chain reproduces fluid_css_ec_branch.csv at k = 0.75 to 0.88 to 1e-9 in y. The down chain may lose the
root below k about 0.05 (sonic point moves toward the centre as z_s / sqrt(k) tends to 0.739).

## Scored, 2027-01-01 03:4x UTC
| Forecast | Outcome |
|---|---|
| Stage 1: stored numbers to 8 digits, in minutes | held (dy 2.8e-14 against the arb solver) |
| Stage 2: no level point at k = 1/3 (70%) | held |
| Stage 3: less than 1/2 turn per side | MISSED: 1.0957 turns in all, 0.548 per side |
| Stage 4: rings 0 for most k | held (0 for all 89 k) |
| Stage 4: 40% that some k has a pair | MISSED (none) |
| Up chain reproduces EC CSV to 1e-9 in y | held (3.6e-15) |
| 6 to 15 s per k | MISSED (38 s per k up) |
| Down chain may lose the root below k 0.05 | MISSED: root found to k = 0.01 after the ODE centre replaced the series centre below k 0.11 |
