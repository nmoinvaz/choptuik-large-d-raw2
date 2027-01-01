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
