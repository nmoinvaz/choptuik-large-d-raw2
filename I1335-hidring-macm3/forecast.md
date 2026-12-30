# Forecast

## Step 1, written 2026-12-30 00:20 UTC, before any run

Result: at D 3.1125, 3.1 and 3.0475 both rings are found. At D 3.1 x(tau = 0) is within 0.014 to 0.016 (stable) and
0.033 to 0.043 (unstable). The 0.05 miss of the 401-node sample is a resolution fault: a sample on 0 < x < 0.3 brings
it below 1e-4.
Time: one sample 2 to 10 min at M 384, 5 to 20 min at M 512. One ring search 3 min. Step 1 in all 1.5 h.

## Step 2 (written 2026-12-30 00:49 UTC, before any complex-x run)

Method: inner samples 0 <= x <= 0.3 of the stored states at D 3.45, 3.475, 3.5, 3.55, 3.6; a and c interpolated in D at fixed x and phase for the small steps.

- Merger at D 3.4628 +- 0.0002 (scale: how well Re and Im of x(D) extrapolate to the merger), trace there 2.00 +- 0.02, turns 1.00 +- 0.01.
- At D 3.475 and 3.5 the ring is at x = 0.0909 - 0.0079i and 0.0946 - 0.0142i within 2e-3 in each part (the unchecked guesses).
- It can be followed with two samplings agreeing to 1e-4 in x up to D 3.54, and is lost or stops agreeing before D 3.6.
- Rate formula against ring_waves_rates.csv at 64 and 128 lobes: within 0.03 at D 3.475 and 3.5.
- Run time: under 1 h in all.

## Step 3 (written with step 2, before any run)

A singular point of the solution at complex x exists (it keeps its place within 5% in |x| when harmonics and nodes are raised), at D 3.55 near |x| = 0.07 to 0.09, and the ring's path reaches it at D 3.55 to 3.65.

## Step 4: solutions 2 and 3 above their last real pair (written 2026-12-30 01:38 UTC, before the run)
- Run: ring_map.py above (RT states, windows 0.08..0.6, series cut 45 and 30). Time: 20 min, mostly samples.
- Solution 2: the pair of D 3.73125 meets at D 3.743 +- 0.003 with turns 1.526 and trace 2; a complex ring goes on above it, to 4.13 at least.
- Solution 3: the pair of D 3.85 meets at D 3.873 +- 0.004. The ring with trace -8.6 at 3.85 passes -2, is stable for a short
  range, and meets the other at trace 2: the same kind of end as solution 2. A complex ring goes on to 3.95 at least.

## Step 4a: missing partners (written 2026-12-30 01:44 UTC, before the run)
- Cause of the miss: newton_scan never shortens a rejected step, so a start stalls, and the net (26 x 21) is coarse against a basin
  that shrinks as 1/trace.
- With step halving and continuation in D: solution 3 has 4 rays at D 3.4, 3.45, 3.5 and 3.55, and at D 3.35 too. The missing
  ones are unstable with |trace| above 100. Time: 30 min.

## Step 4b: pairs at low D (written 2026-12-30 01:44 UTC, before the run)
- Solution 1: 1 pair at D 3.045. Solution 2: 2 pairs at D 3.1. Solution 3: 3 pairs at D 3.05. Low confidence on solution 3.
- Time: 40 min.

## Step 4c (same time)
- The turns at a merger are not tied to the solution number alone: each pair of one solution has its own value
  (solution 2: about 1.53 and 2.12).

## Runs beyond, bend, growth (2026-12-30 01:55 UTC)
beyond: about 10 min; the polar ring continues past D 3.55 and agrees with the other coordinate system to 0.01 in trace. bend: about 15 min; same ring at bend 0.05. growth: about 15 min; end of growth at l = 256 near D 3.4717 (value given with the question), solved 3.47134.

## Step 4b, lower D (written 2026-12-30 03:03 UTC, before the run)
Solution 3 at D 3.02 and 3.01, solution 2 at 3.02 and 3.01: no new pair; the net finds only rays that continue known ones.
Time: 25 min. Controls of `ring_map.py check`: the run passes, each mutation exits 1, 10 min.

## Small-x pair at D 3.01 and 3.02 (written 2026-12-30 03:13 UTC, before the run)
Seen: a fourth pair of solution 3 at D 3.01 and a third of solution 2 at 3.02 and 3.01, x below 0.08.
Forecast: it is real. It survives a second grid of the state, the net down to x = 0.005 and twice the integration steps,
and it meets with trace 2 at D between 3.02 and 3.04 (solution 2) and between 3.01 and 3.02 (solution 3). Time: 20 min.

## Lower pairs and the small-x pair (written 2026-12-30 03:31 UTC, before the runs)
Lower pairs meet at: solution 2 second D 3.338 +- 0.002, turns 2.12; solution 3 second D 3.505 +- 0.003, turns 2.63;
solution 3 third D 3.25 +- 0.01, turns 3.40. Time 20 min.
Small-x pair: solution 2 meets near D 3.04 +- 0.01, solution 3 near D 3.02 +- 0.005. Time 20 min.

## Solution 1 net down to x = 0.005 (2026-12-30 04:30)
Forecast: at D 3.0475 the finer net from x = 0.005 finds only the two rays of the one pair. 5 min.

# Scores (written 2026-12-30, after the runs)

Times were not recorded per item, so only results are scored unless a time is given.

| item | outcome |
|---|---|
| Step 1: x at D 3.1 of 0.015 and 0.038 | missed: 0.0196 and 0.0434 |
| Step 1: the 0.05 miss is a resolution fault | met: at most 1.7e-6 on inner samples |
| Step 2: merger at D 3.4628 +- 0.0002, trace 2 | met: 3.46268, trace 2.0000 |
| Step 2: turns 1.00 +- 0.01 there | missed narrowly: 0.983 |
| Step 2: x at D 3.475 and 3.5 within 2e-3 of the first values | met |
| Step 2: two samplings agree to 1e-4 in x up to D 3.54, lost before 3.6 | first part met (5e-6); second missed, the ring goes on to D 10 |
| Step 2: rates within 0.03 at 64 and 128 lobes, D 3.475 and 3.5 | met: 0.016, 0.007, 0.007, 0.003 |
| Step 3: a singular point near abs(x) 0.07 to 0.09 keeps its place | met on the rational continuation: 0.0711 - 0.0301i |
| Step 3: the ring's path reaches it at D 3.55 to 3.65 | missed: the path stays at least 0.024 away up to D 4 |
| Step 4: solution 2 meets at D 3.743 +- 0.003, complex ring to 4.13 | met: 3.74047; turns 1.512 against 1.526, missed narrowly |
| Step 4: solution 3 meets at D 3.873 +- 0.004, same kind of end | met: 3.87042; on interpolated samples |
| Step 4a: cause of the miss, 4 rays at D 3.35 to 3.55 | met |
| Step 4b: 1, 2 and 3 pairs | met at D 3.0475, 3.1, 3.05; fails just above D 3 |
| Step 4c: a merger's turns differ pair by pair | met |
| beyond: polar ring past D 3.55 to 0.01 in trace | not tested as written: a rational continuation was used instead |
| bend: same ring at bend 0.05 | partly: 15 of 20 runs within 0.025 |
| growth: end at l = 256 near D 3.4717 | met: 3.47141 |
| lower D: no new pair at D 3.01 and 3.02 | missed: one more pair each for solutions 2 and 3 |
| small-x pair: meets at 3.02 to 3.04 (2), 3.01 to 3.02 (3) | missed narrowly for solution 2 (3.048), met for 3 (3.019) |
| lower pairs: D and turns of the three | D met for all; turns of solution 3 third missed (3.298 against 3.40) |
| small-x pair forecast time of 20 min | missed: longer |
| solution 1 net to x = 0.005: only the two rays | met |

## Singular point at three D (2026-12-30 04:44 UTC, before the run)
Seen on the existing 192-harmonic, 160-node samples: at tau = 0.4 T the point nearest the real axis is at 0.0635-0.0246i,
0.0660-0.0264i, 0.0711-0.0301i for D 3.475, 3.5, 3.55.
Forecast: at D 3.475 and 3.5 it keeps its place to 5e-4 with 256 harmonics, 240 nodes and the narrower window. 15 min.
Score: met. At tau = 0.4 T it moves by at most 1e-4 between samplings. At 0.48 T it moves by up to 1.6e-3 (D 3.55).
