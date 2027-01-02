# Forecasts

## flow_period from the data alone (written 2027-01-01 22:39 UTC, before the run)

Start: march_from_center.py start K, from solution_harmonics.csv alone. Solver: flow_period, default grid (20 pieces),
2 threads, the period of the start moved by 0, +0.1 % and -0.1 %.

| solution | forecast | minutes per solve |
|---|---|---|
| 2 | converges from all three, to 7.696308522514 within 1e-9 | 5 |
| 3 | converges from all three, to 11.32497234544 within 1e-9 | 10 |
| 4 | converges, to 15.01151905 within 1e-7 | 20 |

Doubt: the start is good to about 1e-5 and carries a kink where the march stops; the series on the cone may remove it.

## All six (written 2027-01-01 22:48 UTC, after a two-step probe of solution 2 gave a residual of 1.2e-6 from 1.2e-1)

Starts rebuilt: the first ones took the march's dh/dr next to the cone and the solver rejected every step (run/void1).

| solutions | forecast | minutes per solve |
|---|---|---|
| 1, 2, 3 | converge from +0.1 % and -0.1 %, to the file's period within 1e-9 | 5 |
| 4, 5 | converge from both, within 1e-8 | 8 |
| 6 | at least one of the two converges, within 1e-6 (its start is the coarsest) | 12 |

## Solutions 5 and 6 again (written 2027-01-01 22:58 UTC)

Score of the first try: wrong. With 20 pieces the solver could not evolve their starts at all (exit 101, logs solve5_*, solve6_*).
One change: shorter pieces, 30 for solution 5 and 36 for solution 6. Forecast: the starts evolve and solution 5 converges in 15 min; solution 6 is even odds.

## Score (written 2027-01-01 23:13 UTC, table run/summary.txt)

| solutions | forecast | found | score |
|---|---|---|---|
| 1, 2, 3 | converge from both sides within 1e-9, 5 min per solve | all six solves converge; period minus file 8.6e-14, -1.8e-12, -1.9e-11; 1.5, 4 and 8 min | right, but solution 3 took longer |
| 4, 5 | converge within 1e-8 | no start evolves (exit 101) | wrong |
| 6 | one of two converges | no start evolves (exit 101) | wrong |
| 5 again, shorter pieces | starts evolve, solution 5 converges | exit 101 | wrong |

Later probes, no forecast written since each took seconds: degree-18 fit next to the cone, 256 points in the march, 30 and 40 pieces,
for solutions 4 and 5 (probe4_*.log, probe5*.log): all exit 101.

## Solution 4 from a march with 256 points (written 2027-01-01 23:25 UTC, before the run)

The start now evolves (192 points: exit 101). First Newton step: residual 0.48 to 0.46, damped to 0.041 of 7.3.
Forecast: even odds that it converges to the file's period within 1e-8; if it does, 10 to 25 steps at 2 min each.
Stop rule: 60 min per side.

## Score of the solution 4 forecast and a continuation (written 2027-01-02 00:11 UTC)

Not converged after 10 steps and 45 min on either side (forecast: even odds, 10 to 25 steps at 2 min each; the steps took 2.5 to 6 min).
Residual 0.48 to 0.13 (up) and 0.11 (down), damped step 0.18 and 0.20.
Continuation from both states, no dh, it=8, until 00:58 UTC at the latest. Forecast: one chance in three that one side converges.

## Score of the continuation (written 2027-01-02 00:26 UTC, summary4.txt)

Forecast: one chance in three that one side converges. Found: both converge, 6 more steps each. The forecast was too low;
the first run had only met the solver's cap of 10 steps.

## Correction to the "Later probes" line (written 2027-01-02 00:29 UTC)

The degree-18 starts were themselves bad (residual 1e4 and more in the unused field equation, constraint.log), so their
exit 101 says nothing about a higher degree.
