# forecast.md (ringend, #1335)

Written 2026-12-29 22:55 UTC (start 22:53 UTC), before any ring is re-measured.

## Step 1: the two rings against D

From the stored rows of notes/LIGHT_RAYS.md section 3a (trace of stable ring -0.23, -1.67, -1.95 at D 3.2, 3.3, 3.4;
unstable 34.9, 18.7, 9.6) and the unchecked scan (separation 0.0362, 0.0396 (3.3), 0.0310 (3.4), 0.0153 (3.45)):

1. The pair comes together: separation in x goes as sqrt(D_end - D) near the end. D_end = 3.4625 +- 0.01 (spread over
   fits and samplings).
2. det of the return map is 1 to 1e-6 for every ring.
3. The stable ring's trace is already near -2 at D 3.4, so it reaches -2 and not +2: "both traces go to 2" is expected
   to FAIL. If it does, the end is not a plain saddle-node of the half-echo map, and step 2's cubic form
   x'' = a (D - D_end) + b x^2 does not apply as written (a flip, or a saddle-node of the map over a whole echo, may).
   If the pair does merge with traces to +2, I was wrong about the trace sequence.
4. Turns per half echo of both rings: 1.05 to 1.07 at D 3.4, going together to about 1.07-1.09 at the end.
5. Two samplings at D near the end: ring x and traces agree to 1e-4 relative (nodes) and the end moves less than 0.002.

Time: RT solves of solution 1 near D 3.45 at M 64: about 4 minutes each (rt_values.csv: 251 s at D 3.525). Ten states,
three at a time: about 20 minutes.

## Step 2: half echoes a ray stays above the end (preliminary, 2026-12-29 23:24 UTC)

Written before any ray is run for this task. Not blind: the task text and notes/LIGHT_TRAP.md give the reopening x of
the D 3.45 ring ray at D 3.475 (0.060, 0.085, 0.520) and at D 3.5 (0.067, 0.183, gone). The numbers below come from
the normal form, not from reading those rays.

Rescale u = b (x - xc), v = b y: u' = v, v' = k + u^2 with k = ab (D - D_end). Only ab enters T. Start: stable ring of
D 3.45, u0 = -sqrt(ab (D_end - 3.45)), v0 = 0. ab comes from the traces at D 3.45 (4 ab (D_end - D) = (tr - 2)^2:
about 130, range 100 to 165 over the two traces) and D_end 3.4625 (range 3.458 to 3.474 over the three estimates).
Time to u = 30 (T is nearly independent of the exit):

| D | flow, ab 132, D_end 3.4625 | map, same | range over ab 100-165, D_end 3.458-3.474 (flow) |
|---|---|---|---|
| 3.475 | 2.7 | 2.1 | 2.4 to 3.6 |
| 3.5 | 2.0 | 1.6 | 1.8 to 2.4 |
| 3.55 | 1.5 | 1.1 | 1.4 to 1.8 |
| 3.6 | 1.3 | 1.0 | 1.2 to 1.5 |

Forecast of half echoes to leave x = 0.3: 2.7, 2.0, 1.5, 1.3 at D 3.475, 3.5, 3.55, 3.6 (flow form), with the map
form 20 to 25 % lower. The normal form is not valid there: k = ab (D - D_end) is 1.7 at D 3.475, not small, and the
passage is one to three steps. I expect the 15 % bar at D 3.475 and 3.5 to be met by neither form on its own. The
ranges above, not the 15 %, are the honest error of this forecast.

Exponent: area-preserving, so T ~ (D - D_end)^(-1/4) at ab (D - D_end) small. In this range T falls only from 2.7
to 1.3 over a factor 10 in D - D_end, a local exponent of about -0.3 at best; it cannot separate -1/4 from -1/2
(which would be -0.5). The exponent is therefore taken from the planted map (-0.27 found) and from states just above
D_end, where T is long, not from rays at 3.5 and higher.

The step is redone with the traces and D_end of the new states, and the table above is replaced (kept, not edited)
by a second forecast written before the rays.

## Step 2b: do the two rings alone give the ends of wave growth? (written 2026-12-29 23:57 UTC, before `predict` ran on any rings near the merger)

Formula. A wave with l lobes has, per half echo, the multiplier
lambda = exp(n T_h / 2) exp(-i L S) exp(-i (m + 1/2) theta), L = l + (n - 1)/2, m = 0.
S is the angle turned per half echo, theta = arccos(tr / 2) the angle of the return map, T_h the half echo in tau.
Below the merger S and tr of the two rings are series in sigma = +-sqrt(u), u = D_end - D (unstable ring +sigma,
stable ring -sigma):
(S_u - S_s) / 2 = sigma^3 P(u), (tr_s + tr_u) / 2 - 2 = u E1(u), (tr_u - tr_s) / (2 sigma) = Q(u).
Above the merger sigma = i sqrt(eps), eps = D - D_end. Then
ln |lambda| - n T_h / 2 = - L eps^(3/2) P(-eps) - (m + 1/2) |Im theta|,
Im theta from tr_c = 2 - eps E1(-eps) + i sqrt(eps) Q(-eps). Growth ends where this equals - n T_h / 2.
P, E1, Q are fitted to rings below the merger; no wave is used. In the normal form
|Im S| = (2/3) a^(3/2) b^(-1/2) eps^(3/2) and |Im theta| = (a b eps)^(1/4), with a, b as in step 2.

Orders. Leading balance: L K eps^(3/2) + (1/2) (a b eps)^(1/4) = n T_h / 2, so eps ~ L^(-2/3) at large L and
the zero-point part dominates at small eps. The expansion is in 1/(L eps^(5/4)); the first correction to ln |lambda|
is of order 1/(L eps^(5/4)) relative to the leading terms and contains the third and fourth derivatives of the map,
which the trace and the angle of the rings do not fix. Corrections inside the series: the sigma^2 term of the trace
(relative sqrt(eps)) and the sigma^5 term of the angle (relative eps).
In a planted quantum cubic-plus-quartic oscillator the formula is within 0.2 % to 21 % of the exact resonance
(ring_end_waves.py planted, exit 0; the three controls halve, nozp, flip exit 1), the miss being largest at small
L eps^(5/4) and falling like 1/L.

Bars, fixed now. (a) The ends for l = 16, 32, 64, 128 within 10 % of (D_end_wave - D_end) of the table
`wave_lobes_zeros.csv`, and l = 8 within 15 %, with D_end the merger from the traces. (b) Re lambda of the formula within
0.03 of the table at every row with D - D_end <= 0.05. (c) The controls (angle difference halved, no zero-point part)
miss (a) at l = 128. If (a) misses by more than 10 %, the miss is read against the 1/L term: in the planted oscillator
it changes sign with eps (exact minus formula is +0.157 at eps 0.01, L 8 and -0.044 at eps 0.06, L 8), so no sign is forecast.
Local exponent d ln eps / d ln L of the formula's ends is reported; the leading law gives -2/3, the table's fits -1/2.

## Step 2, second forecast (written 2026-12-30 01:05 UTC, before any ray of this task was run above D_end)

Inputs: the eight RT pairs of D 3.3997 to 3.4622 (`r1/rt_pairs.csv`); the merger 3.46266 (3.46252 to 3.46270, from
((tr_u - tr_s)/2)^2, tr_s + tr_u and g^(2/3)); the normal form from analytic combinations (degree 2 slope at D_end)
instead of the single traces, which carry a (D_end - D)^(3/2) term. Result: a b = 127.5 (window D >= 3.39) and 129.0
(D >= 3.43); a/b = 0.0607 and 0.0606; a = 2.78 to 2.80, b = 45.8 to 46.1 (RT x). `r2/step2_forecast_numbers.txt`.

Ray: starts at the stable ring of D 3.46221 at phase 0 (x 0.3646838, y -0.867254, RT gauge), at rest in the normal form.
"Leaves" = x at a half-echo return differs from the start by delta; a fractional count by linear interpolation.
delta is a choice: 0.05, 0.1 and 0.2 are all reported; the bar is judged at delta 0.1, fixed now (the bar of 15 % in the
count at D 3.475 and 3.5 is the task's; the delta is mine and is not changed afterwards).

Forecast at delta 0.1 (the two windows agree to 1 %; D_end range changes nothing at the digits shown):

| D | map (half echoes) | flow |
|---|---|---|
| 3.475 | 1.57 | 2.04 |
| 3.5 | 0.93 | 1.29 |
| 3.55 | 0.40 | 0.88 |
| 3.6 | 0.25 | 0.71 |

The map is the model of a ray that is looked at once per half echo, so its numbers are the forecast; the flow is
shown as the bracket. A count below 1 means the first return is already past delta. I expect the 15 % bar to be missed
at D 3.5 because the count is near one and k = a b (D - D_end) = 4.8 at D 3.5 is not small (the cubic term of the map
is not in the normal form). At D 3.475 (k = 1.6) I expect 1.57 +- 25 %, a miss or a marginal hit. The honest error is
the spread between map and flow, 30 to 40 %.

Exponent: the area-preserving form gives T ~ (D - D_end)^(-1/4); a non-area-preserving map -1/2. Rays that start
at the ring of D 3.46221 at D above 3.4627 with (D - D_end) from 1e-4 to 1e-2 are the only ones that can tell: planted
map exponent -0.267. Real rays are run at D_end + 1e-4 ... 1e-2 by interpolating the background in D between the
states of D 3.46221, 3.46455 and 3.46689 (p and m are not even in x; a and alpha are; background interpolation is linear in D
of the sampled rho on the same nodes). Forecast: -0.27 +- 0.05.

## Scoring (written 2026-12-30 01:50 UTC; the text above is not changed)

### Step 1 (files: `r3/fit_lo*.log`, `r2/ring_end_rings.csv`)

| # | forecast | found | score |
|---|---|---|---|
| 1 | D_end 3.4625 +- 0.01, separation goes as sqrt(D_end - D) | D_end 3.46266 to 3.46269 (median of 5 or 6 analytic estimates, spread 3.46239 to 3.46284); sep^2 is linear in D (slope -0.236 to -0.243) | hit |
| 2 | det = 1 to 1e-6 | 1 to 1e-9 or better at every row | hit |
| 3 | stable trace reaches -2, "both traces go to 2" fails | stable trace has a minimum -1.956 near D 3.40, then rises to +1.529 at D 3.46221; unstable falls 9.59 to 2.49; both go to +2 | WRONG: a plain saddle-node of the half-echo map, the step 2 form applies |
| 4 | turns 1.05 to 1.07 at D 3.4, rising to 1.07 to 1.09 | 1.050 and 1.071 at D 3.3997, falling to 0.984 and 0.984 at D 3.46221, the pair comes together | WRONG in direction |
| 5 | samplings agree to 1e-4 | nodes 160, 240 and 40, harmonics 24: x and traces agree to 3e-9 | hit |

### Step 2 (files: `r3/ring_end_rays.csv`, `r3/score.log`, mutations `r3/score_mut_*.log`)

Declared forecast (the map, delta 0.1) against rays of the stable ring of D 3.46221, RT gauge:

| D | map | flow | rays | rays against map | rays against flow |
|---|---|---|---|---|---|
| 3.475 | 1.57 | 2.04 | 2.061 | +31.3 % | +1.0 % |
| 3.5 | 0.93 | 1.29 | 1.229 | +32.1 % | -4.7 % |
| 3.55 | 0.40 | 0.88 | 1.00 to 1.78 | | +13.6 % (low end) |
| 3.6 | 0.25 | 0.71 | 0.784 | | +10.5 % |

The bar (15 % in the map's count at D 3.475 and 3.5) is MISSED, +31.3 % and +32.1 %. The flow, the upper end of the
bracket I gave, is within 5 % at both. I had written that D 3.5 would miss and D 3.475 would be marginal; D 3.475 missed too.
Why the map undercounts was not tested (both counts are fractional); the cubic and higher terms of the map, outside the normal form,
are the candidate.
Exponent forecast -0.27 +- 0.05: found median -0.270 (range -0.322 to -0.227 over 12 windows of 3 or more of the five
D below D_end + 0.005; local -0.27, -0.25, -0.35): area-preserving, -1/4 and not -1/2. Hit.
Departures from the forecast text: rays were run on RT states walked to each D with `rtshoot walk` (not on an
interpolated background); the nearest point D 3.462757 left between returns (8.0 to 9.0 half echoes at delta 0.1).
Step size: RK4 with 800, 1600 and 3200 steps per half echo give the same counts to the digits shown at D 3.463007 and 3.475.

### Step 2b (files: `r3/predict_*.txt`)

Degree not fixed in the forecast. Degree 2 on D >= 3.39 and on D >= 3.43: bar (a) met (ends +13.4, +7.4, +4.5, +2.9, +2.1 %
and +12.6, +6.7, +3.8, +2.2, +1.3 % of the distance from D_end for l = 8 to 128). Degree 1: met only for D >= 3.43
(+14.8 ... +1.6 %), missed for D >= 3.39 (+19.7 ... +3.3 %). Degree 0: -4.6 ... -8.3 %, met but the sign is the other way.
Bar (b) (|Re lambda| within 0.03): MISSED at l = 8, 16, 32 (largest 0.10, 0.06, 0.035), met at l = 64 and 128 for the
degree 2 fits. Controls (angle difference halved, no zero-point part, sign flip) miss bar (a): all exit 1.
The formula minus the table at the zeros is almost constant in D at fixed l and falls as about l^(-1/2); no cause found.

## Step 4: solution 2 (written 2026-12-30 01:55 UTC, before the walk or any ring of solution 2 above D 3.73125 exists)

Stored (raw2 `I1335-ringsup-dh610/csv/rings_all.csv`): solution 2 at D 3.73125 has a stable ring with trace -1.371 and an
unstable one with trace +7.087, turns 1.5255 and 1.5264, x 0.2863 and 0.3239 (RT gauge); no ring at D 3.83125. Solution
1 had trace -1.44 / +7.45 at D 3.42471, 0.038 below its end, and -0.99 / +6.28 at 0.025 below it.
Forecast: the pair of solution 2 ends in a saddle-node as that of solution 1 does (both traces go to +2, det 1, the
separation in x goes as sqrt(D_end - D)); D_end = 3.77 +- 0.04 (reading the solution 1 sequence as a ruler for the trace
only; the scale of D is not known for another solution). Samples: RT states walked from the stored D 3.73125 and 3.53125
(`rtshoot walk`, step 0.01) to D 3.80, sampled at nodes 160, three pairs or more below the end are needed for a fit; with
fewer, only the bracket and the trend of the traces are reported.
Solution 3 (stored scans only, no new states): rings at D 3.85 are two unstable ones (traces -8.63 and +18.71) and at D 3.8
none, so there is no stable ring to merge with; forecast: its end is of another kind than a saddle-node of a stable and an
unstable ring, which the stored rows cannot settle (a hole in the scan is not a proof of none, as the note says).
Time: walk 8 states at about 45 s, sampling about 1 min each: under 20 minutes.

## Step 3 (written 2026-12-30 02:05 UTC)

No forecast was written before step 3 was computed. The identities were derived and checked symbolically first, then the
numbers were read from them (r3/derive.log, identity.log, margin.log). What was found: the needs 1.113 to 1.245 and the
supply 1.186 to 1.268 are each smooth through D_end; the merged ring's need is 1.17523 and the supply meets it 0.00885 above
D_end. No claim of a cause is made, because need and supply change with the weight and the gauge (notes/RING_END.md 4).

## Step 4 walk, first try void (written 2026-12-30 02:08 UTC)

The first walk (`r4/s2_walk.sh`, `--top` at its default 1e-12) stopped at D 3.74125 with 0 points: at M 96, the largest
size in this build, the top quarter of harmonics is 1.5e-11. Its folder is `r4/VOID_s2_walk_top1e-12`. The second try
(`r4/s2_walk2.sh`) passes `--top=1e-9`, stages of one step of 0.02 to 3.75, 3.77, 3.79 and 3.81, each sampled when done.
A background carrying a truncation of up to 1e-9 moves a trace by about that much; the end is fitted from changes of order
1e-2 to 1e-4 in the traces, so this is not expected to matter, and it is checked by the det (1 to 1e-8) of the rings. Time:
about 10 to 20 minutes a stage at M 96 (the first Newton took 386 s at M 64 and 612 s at M 96).

## Step 4 scoring (written 2026-12-30 03:36 UTC)

Walk: the states D 3.73325, 3.73525, 3.73925, 3.74525 (step 0.002 to 0.006 at `--top=1e-9`, M 96) took 65 minutes, not the
20 forecast (310 to 740 s a state, not 45 s). The 0.02-step stages of `s2_walk3.sh` were void (stopped, `r4/VOID_w3_3.77`).
Result: four pairs at D 3.73125, 3.73325, 3.73525, 3.73925 (det 1 to 1e-8, traces -1.371/+7.087 to +0.300/+4.034), and none at
D 3.74525 or 3.75 (scans with `--scan=1`). D_end of solution 2 = 3.74122 (six analytic estimates 3.74118 to 3.74123).
The forecast 3.77 +- 0.04 holds (miss -0.029, inside the +-0.04), but the pair was only a few steps from the end, so the point
was within the spread of the guess, not tested by it. The saddle-node form is met: both traces go toward +2, the
separation squared falls linearly (1.41e-3 to 2.81e-4). Solution 3: stored rows only, as forecast.
Solution 3 scoring: the forecast "another kind than a saddle-node" was based on no stable ring at D 3.85. The two rings there
have traces on opposite sides of 2 (-8.63, +18.71) and turns equal to 2e-3, which is also how a pair far below a saddle-node
looks. The stored rows neither show nor refute a saddle-node (notes/RING_END.md 5), so the forecast is not supported.
