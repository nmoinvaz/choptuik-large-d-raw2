# forecast, lrev (#1326), written 2027-01-01 19:58 UTC before reading the note's proof or code

The code is float64 with a margin (per PROOF_STEPS 9 style). My expectation: the enclosure is correct in its main structure (the comparison flow is the
method of the published proof) and my own program gives a value near theirs within a factor 2 (tube raised by 2 rec is the big factor). Likely gaps, in order of
probability: (1) sets: E_eta_m at the end versus at every time (0.35 that some step uses a set before it is legal); (2) the grid reads (0.3 that one read is at the
wrong end, small effect); (3) float64 rounding accepted by argument, not directed (0.8 that it is a named assumption, 0.2 a gap); (4) the gluing of windows in a group
(0.25). P(at least one gap with an inequality I can state) 0.55. P(my value at 261 is within 20 % of 7.970e3) 0.45; P(power iteration lower bound < their value) 0.97.

## Addendum 2027-01-01 20:25 UTC
Runs: group 261 at per 10, N 250 and 500 (pilot at N 200, per 2 gave L 1.239e4). Forecast: N 500 per 10 takes under 15 min; L within 25% of 7.85e3 (their per-10 value), above it by the one-cell read of the uniform grid (+5 to +30%).

## Scored 2027-01-01 20:38 UTC
- My value at group 261 within 20% of 7.970e3: yes. N 1000 8366, 2000 8101, 4000 7968, at per 80 (+5.0%, +1.6%, -0.0%); N to infinity about 7.83e3 (-1.8%). Forecast 0.45 was too low.
- Lower bound below their value: yes (2.43 group 261, 3.39 group 135); the gap to L is 3300 times, not forecast.
- Gap with an inequality: open.

## Forecast 2 (written 2027-01-01 20:55 UTC, before any run of the two new groups)

Groups: 260 (second largest, their L 7940.034, ratio 0.5154) and 146 (smallest L of the window starting at part 292,
their L 403.957, ratio 0.5020; its first part is a window's first part, so it also tests the gluing). Both at 80 steps.

| quantity | forecast |
|---|---|
| mine at group 260, N 8000 | 7870 (-0.9% of theirs, as at 261), within 0.5% |
| mine at group 146, N 4000 | 403.0 (-0.25% of theirs, as at 135), within 0.5% |
| continuum of mine over theirs - 1 | within 0.3% at both |
| mine r2/(2 rec) | 0.5185 at 260, 0.502 at 146 |
| chain at both groups (seeds 1, 2) | PASS |
| lower bound at 260 | 2.4 (within 10% of 261's 2.43); at 146 about 3.4 |
| run time, one thread | 260 at N 8000: 600 s; 146 at N 4000: 290 s |
| a gap found | 0.1 |

## Forecast 2, scored (2027-01-01, after all runs)

| quantity | forecast | actual |
|---|---|---|
| mine at 260, N 8000 | 7870, within 0.5% of that | 7870.6 (-0.88% of theirs 7940.034) |
| mine at 146, N 4000 | 403.0 | 403.1 (-0.21% of theirs 403.957) |
| continuum mine over theirs - 1 | within 0.3% at both | +0.05% (260), -0.13% (146) |
| r2/(2rec) | 0.5185 (260), 0.502 (146) | 0.5186, 0.5023 |
| chain, seeds 1 and 2 | PASS | PASS at both groups, both seeds |
| lower bound | 2.4 at 260; about 3.4 at 146 | 2.393; 3.012 (11% low) |
| run time | 600 s (260, N 8000); 290 s (146, N 4000) | 492 s; 254 s |
| a gap found | 0.1 | none |
