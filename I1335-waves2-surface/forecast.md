# Forecasts and scores, I1335-waves2

## F1: where growth ends on solutions 2 and 3 (written 2026-12-30 16:21 UTC, pushed in 59d30e1be, before any run on solution 2 or 3)

Numbers: solver/newmath/waves_higher_forecast.csv (`waves_higher.py forecast`).

A (the reading "light that stays feeds the wave"): the ring end plus solution 1's excess at the same l.

| l | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| solution 2 | 3.830 | 3.818 | 3.800 | 3.783 | 3.770 |
| solution 3 | 3.959 | 3.947 | 3.929 | 3.912 | 3.899 |

B (the rings alone, ring formula of RING_MAP.md section 4 on the complex ring; for solution 1 it overshoots by 0.049, 0.018, 0.007, 0.0025, 0.0009 at l = 2 to 32)

| l | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| solution 2 | 4.57 (extrapolated) | 4.21 (extrapolated) | 4.00 | 3.89 | 3.83 |
| solution 3 | 5.10 | 4.78 | 4.48 | 4.24 | 4.08 (all extrapolated past D 3.95) |

Rates of the most growing ring waves of solution 2: D 3.43: +0.44 (l = 2), +0.41 (l >= 4). D 3.53: +0.57.

Scoring, fixed now:
- A passes at an l if the measured end is within 0.02 of it. B passes within 0.05 (only where not extrapolated).
- The verdict on the reading: a power law D_end(l) = D_inf + A (l + (D-3)/2)^-p through l = 8, 16, 32.
  |D_inf - 3.7412| <= 0.02: the ends tend to the ring end. > 0.05: they do not. Between: not decided.
  The spread over other fits (l = 4, 8, 16; fixed p = 0.5; log law) is quoted with it.
- If some wave grows at D 4.53 or 5.03 with l = 32, the reading needs something other than the ring.

Time: the runs for solution 2 (8 D, 5 l) take under 2 h on 6 processes.

## Bars

- 16:30: sample checks. c(0) slicing against time map: 1e-6 first (solution 1); raised to 1e-4 at 16:42 after solution 2 states of M 64 missed it
  (3.5e-6 at D 3.73, 6e-5 at D 3.38), independent of NX, n and rtol, so the state sets it. A false root gives 0.34, the mutant a 0.028.

## F2: pilot, solution 2 D 3.53125 l = 32 and l = 2 (16:47)

Time: under 10 min each with the three checks. Result: both grow; l = 32 between +0.3 and +0.6 (ring: +0.57).

## F3: solution 2 rates (2026-12-30 16:49 UTC)

7 states (D 3.53 to 5.03, without 3.43 and the pilot) x l = 32, 16, 8, 4, 2, three checks each, 4 processes.
Time: 40 min. Result: every l grows at D 3.53; every l has stopped by D 4.53; l = 32 stops between D 3.73 and 3.83 (forecast A: 3.770).

## F4: solution 2 D 3.53, x_min 0.001 (2026-12-30 16:54 UTC)

F3 batch stopped: x_min 0.01 is inside the ring (polar x 0.005..0.033 at xi 0.2); pilot l=32 moved 0.136 -> 0.634 at x_min 0.005.
l = 2, 8, 16, 32 with x_min 0.001: time under 25 min; result: converged, l=32 near +0.55 (ring 0.57).

## F5: solution 2 round 1 (2026-12-30 17:07 UTC)

l = 2, 4, 8 at D 3.43 (re-solved), 3.53, 3.73, 3.83, 3.93, 4.13, 4.53, 5.03; x_min 0.001, cfl 0.2; three checks; 6 processes.
Time: 45 min. Result: all three l grow at D 3.43 to 3.73 (rates within 0.1 of the ring rate at 3.53), none at D 4.13 and above;
l = 8 stops between D 3.73 and 3.93.

## F6: solution 2 l = 16, 32 and crossings (2026-12-30 17:49 UTC)

l=16 at 3.73, 3.83, 3.93 and l=32 at 3.73, 3.83: 5 processes, x_min 0.001, cfl 0.2, time 75 min (l=32 ~70 min).
Result (from the rings-alone forecast): l=16 stops near 3.89, l=32 near 3.83.

## F7: solution 3 (2026-12-30 19:00 UTC)

Rings-alone forecast: l = 8 ends near 4.475, l = 16 near 4.235, l = 32 near 4.08. First runs: l = 16 at D 4.22 and l = 8 at D 4.5,
x_min 0.001, cfl 0.2: about 25 min each; result: both within 0.15 of zero, l = 16 at 4.22 near zero or below.

## F8: solution 3 l = 32 (2026-12-31 00:36 UTC; laptop was in standby 20:44-00:35)

At D 4.1 (sample exists): 2 h with checks; result: decaying. l = 32 ends between 4.0 and 4.1, near 4.05.

## F9 (2026-12-31 00:52 UTC): on battery; l = 32 at D 4.1 rerun with --nochecks

Main grid only, time under 45 min; result: decaying.

## F10 (2026-12-31 00:56 UTC): controls on solutions 2 and 3

Own field at solution 2 D 3.53 and solution 3 D 4: PASS; with --mutate=a1: FAIL. Angular term dropped at solution 2 D 3.53 l = 4: rate near 0, not +0.682. About 15 min.

## F11 (2026-12-31 01:27 UTC): the damping term

Solution 3 D 4, l = 0: the field itself is off by 0.076 at diss = 5 and 2.4e-4 at diss = 0 (dense half-echo matrix). Rates at l = 16 rerun with --diss=0 --nochecks: forecast each moves by under 0.02, about 10 min per run.

## F12 (2026-12-31 01:43 UTC)

Second program on solution 3 D 4.1 l = 16 within 0.005 of +0.179, or no smooth mode; about 15 min. Solution 2 D 3.83125 l = 32 at --diss=0: within 0.02 of +0.048; about 25 min.

## F13 (2026-12-31 02:12 UTC)

Second program on solution 3 D 4.1 l = 16: FAIL (-1.993, not +0.179); F12 missed. Now l = 4 at D 4.22: within 0.005 of +0.4505, about 15 min, stopped at 02:35.

## Scores (2026-12-31 03:02 UTC)

- F1: A missed at every l. B passed at l = 8, 16, 32 of solution 2; its rates missed. waves_higher_score.csv.
- F2: missed: l = 32 gave +0.136, not converged (x_min inside the ring). F3: batch stopped for that reason, not scored.
- F4: missed: l = 8 and 16 were not converged at the default time step, and no l = 32 value came from that round.
- F5: growth at D 3.43 to 3.73 passed; "none at D 4.13 and above" missed (l = 2 and 4 grow at 4.13).
- F6: passed (3.895, 3.836); time missed.
- F7: missed (l = 16 ends at 4.156, l = 8 still grows at D 4.5 where not converged).
- F8, F9: passed (decays at D 4.1; end 4.045).
- F10: own field passed on solution 2, failed on solution 3 at damping 5: missed. a1 and angular term passed.
- F11: passed (largest change 0.0006).
- F12: second program missed; damping at l = 32 passed.
- F13: not finished at the cutoff.
