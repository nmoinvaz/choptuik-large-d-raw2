# Forecasts for #1335 (written just before the first pilot started, about 04:16 UTC; the clock was not read when the file was made)

Known before: one Taylor step (order 24, 1/128 of a period, 160 bits) takes about 1 s; the remainder is the width that matters:
5e-26 per step at order 24 and 128 steps, 1e-21 at order 30 and 64 steps.

| item | forecast |
|---|---|
| claim 1 pilot, one ray over one half echo at order 28, 80 steps | 80 to 120 s; width of P(z0) below 1e-20; width of the Phi entries below 1e-15 |
| claim 1, box radius r = 1e-12 around a Newton point, enclosed Jacobian | width 1e-9 to 1e-7 per entry (wrapping of the naive box over one echo, times the second derivative of the flow) |
| claim 1, Krawczyk contraction number at r = 1e-12 | about 1e-6 (the stable ring has theta = 0.085, so \|C\| is about 12) |
| claim 4, delta (sup of \|da\|, \|da_x\|, \|da_xx\| over the tube) at which claim 1 still closes | 1e-7, within 1e-8 to 1e-6; the ring moves about 40 delta |
| claim 4, same norm of nq160 minus nq240 and of nq160 minus h24 | 1e-11 to 1e-9; numerical evidence only |

# Scores of the first pilot (2026-12-30 04:18 UTC, order 28, 80 steps, naive interval propagation)

| item | forecast | result |
|---|---|---|
| time | 80 to 120 s | 94 s |
| width of P(z0) | below 1e-20 | 3e-14 (x), 8e-13 (y): missed by six orders; the interval wrapping of the naive box multiplies the 1e-21 per-step remainder by about 1e7 |
| width of the Phi entries | below 1e-15 | 2e-13 to 2e-11: missed; same cause |

## Claim 1 forecast (written 2026-12-30 04:28 UTC, before the ring runs)

| Quantity | Forecast |
|---|---|
| One ring: chord Newton (1 Lohner echo + 4 point echoes) and the Krawczyk echo | about 8 min |
| Width of P(z0) at r = 0 (order 24, 64 steps) | 1e-12 in x, 1e-11 in y (stable ring); seen in the second pilot: 2.5e-13 and 3.5e-12 |
| Width of the Jacobian over r = 2e-10 | 1e-5 |
| Contraction number rho | 1e-3 (stable), larger for the unstable ring |
| K / r | 0.3 |
| delta of claim 4 | not yet forecast |

## Claim 1 scores (written 2026-12-30 05:10 UTC)

| item | forecast | result |
|---|---|---|
| one ring | about 8 min | 7.2 min (430 s) |
| P(z0) width | 1e-12 / 1e-11 | see r2 JSON (order 24, 64 steps: 2.5e-13 / 3.5e-12 at r = 0) |
| Jacobian width over r = 2e-10 | 1e-5 | trace width 3.7e-5 (stable) |
| rho | about 1e-3 | 1.4e-4 stable, 4.9e-4 unstable |
| K/r | about 0.3 | 0.0157 stable, 0.0268 unstable |

## Claim 2 forecast (written 2026-12-30 05:10 UTC, before any enclosing run)

Cheap Newton at order 16, 64 steps: 212 s per iteration (measured, 3 unknowns, second variations).
| item | forecast |
|---|---|
| Newton to the float root at order 16 | converged by iteration 5 (about 18 min) |
| enclosing run (order 32, 64 steps, second = True, r about 1e-13) | 40 min |
| width of H' entries | 1e-9 |
| rho of Krawczyk | 1e-3 |
| D_end enclosure width | 1e-11 (set by r, not by the field) |
| non-degeneracy a, b | both nonzero, a within 20% of 2.78 and b within 30% of 46 |

## Claim 4 forecast (written 2026-12-30 05:30 UTC, before the delta runs finish)

| item | forecast |
|---|---|
| largest delta at which claim 1 (stable ring, order 24, 64 steps, r 1e-6..2e-5) closes | 1e-7 (between 1e-8 and 1e-6) |
| limit | the tube margin 1e-5 and the ring's move of about 30 delta, not the Krawczyk ratio |
| run time per pass | 90-150 s (one more jet pass per step than the unperturbed run) |
| nq160 vs nq240 field difference (numerical evidence only) | about 1e-9 or below, so inside the proved delta |

## Scores (written 2026-12-30 06:26 UTC)

Claim 2 (r6/family_o32.json, order 32, 64 steps, iters 0 from the r5 chord centre, r = rD = 1e-9):

| item | forecast | result |
|---|---|---|
| Newton at order 16 | converged by iteration 5 | did not (order 14-16 truncation too coarse); float start plus one chord step at order 32 |
| enclosing run | 40 min | 804 s (no Jacobian pass: the start was already a chord centre) |
| H' entry widths | 1e-9 | N entries about 1.5e-4 wide (order of rho) |
| rho | 1e-3 | 1.55e-3 |
| D_end enclosure width | 1e-11 | 4e-13 |
| a, b | a within 20% of 2.78, b within 30% of 46 | a = -19.83, b = -19.9: both nonzero, a/b > 0, but the numbers are not the note's (the note's null vectors have another scale) |

The first family run (r5, Lagrange weights at a ball) did not close: rho 2.1. Cause: the cubic weights have no cancellation
over a D ball (J radius 0.012 at rD = 1e-9, against 1.6e-5 after the fix), so the family field is now built from divided differences.

## Claim 4 scores and the a_xxx defect (06:38 UTC)

`field_derivs` had a wrong sign in a_xxx until 06:27. Claim 1 does not use it (K = 1). The claim 2 run and every perturbed run (K = 2) used it, so all were redone in r7 with the fixed code.
Forecast of the joint delta: 1e-7. Result: 3e-11 to 4e-11 (see r7/delta_*.json). A miss of three orders: the worst-case sup-norm amplification of the field norm into the ring is about 1500 to 3300 per unit delta and the Krawczyk radius needs r above that, with rho about 7e5 r.
Forecast of the time per pass: 90 to 150 s. Result: about 100 s. Right.
Claim 2 after the fix: closes, rho 1.1e-3 (before: 1.55e-3), a unchanged [-19.8301, -19.8282], b moved from [-19.96, -19.89] to [-40.75, -40.63]; a/b > 0 either way.
Claim 5, stable ring (r7/twist_stable.json, order 24, 128 steps, 137 s): rotation number [0.17887441, 0.17887587], twist Im d [-262.744, -261.446], Re d contains 0 (+-0.66). No forecast for claim 5 was written before the run: the plan note's rotation number 0.1786 was a rough estimate from the float trace, and is not scored.

## Float64 orbit check of the twist (r7/twist_float), written at 07:04 UTC, after the launch at 06:56

No forecast was written before the launch. Written now, before the result is read: 800 iterates of 3 orbits at 1.5 s per RK4 map is about 1 h per process,
so the runs end near 08:00 UTC. The Richardson slope should be near Im d = −262 (enclosure [−262.744, −261.446]) if the certificate and the float map agree;
a slope off by more than a few percent is a discrepancy to report. Not scored as a forecast of the launch.

Result at 07:19 UTC: both runs ended after about 23 min, not 1 h (the time estimate was wrong by a factor of 2.6). Slopes per |w|^2, amplitude 2e-3, 4e-3, 8e-3:
start offset +: −259.8, −260.6, −270.5, Richardson −259.6. Start offset flipped (`--mutate=sign`): −265.8, −263.9, −270.1, Richardson −266.4.
The certified Im d is in [−262.744, −261.446]. The two float estimates lie either side of it, 1.2% below and 1.4% above its ends' range, and differ from each other by 2.6%.
So the estimate agrees to about 2%, which is the scatter between the two starts (iterates, RK4 error 3e-11 per map and the amplitude convention); it is numerical evidence, not a tight check.
