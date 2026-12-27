# Forecasts and scores (times UTC)

## F1, written 2026-12-26 23:28, D 20, M 57, N 112 and 128

Forecast: both N solved; both periods within 1e-6 of the table's 3.08239958287757 and within 1e-8 of each other.
Under 10 min for the two, peak under 3 GB.

Score (23:45): wrong. N 112 was not solved (181 s, 2.38 GB, Newton steps of 3 to 23), so N 128 did not run. Time and
memory were inside the forecast.

## F2, written 2026-12-26 23:55, D 12 and D 11, M 41, N 48, 56, 64, 88, uend 1.3, series seed, 30 steps

Table periods: D 12 4.83917884165900, D 11 5.31680007799426. p = 16.44 and 15.75 (cone.jsonl).
log10 N^p at N 48, 56, 64, 88: D 12 27.6, 28.7, 29.7, 32.0; D 11 26.5, 27.5, 28.4, 30.6. The worst working case is 26.7.

Forecast: N 88 does not converge at either D. At D 11, N 48 and 56 converge within 1e-3 of the table. At D 12,
N 48 converges within 1e-2. No two N agree below 1e-6 at either D, so neither point is solved with one radius piece.
Under 30 min for the eight runs, peak under 2 GB.

Score (00:16, sweep_table.md): mostly wrong. N 88 did not converge at D 12 but did at D 11, on solution 4. D 11 at N 48
and 56 did not converge. D 12 at N 48 converged, near solution 5. Held: neither point is solved on solution 6, no two N
agree below 1e-6 (D 11 N 64 and 88 differ by 3.0e-06), and the eight runs took under 30 min. Peak memory was not recorded.

## F3, written 2026-12-27 00:18, the first step (probe.py)

Working: solution 4 at D 12 (N 48, 64) and solution 5 at D 10 (N 64), M 41. Failing: solution 6 at D 12 and 11, N 64.
Forecast: the working cases have a first step below 0.3 and converge to the table within 1e-4. Solution 6's smallest
singular value at D 12 is at least 10 times below solution 4's, and most of its big step sits at U above 0.95. With
steps of 0.1 the step stays above 0.3 for all five. Under 15 min in all, peak under 4 GB.

Score of the forecast above (probe.jsonl, probe_table.md, logs/probe_*.log), 2026-12-27 00:31 UTC.
- Working cases, first step below 0.3 and table within 1e-4: held for solution 4 (9.3e-4 and 1.2e-4). Wrong for
  solution 5 at D 10, M 41 N 64: first step 1.86, Newton fails.
- Smallest singular value of solution 6 at least 10 times below solution 4's: held (2.1e5 times, after row scaling).
- Most of the big step at U above 0.95: wrong. 98.5% or more is inside U = 0.5.
- Damped step stays above 0.3: held (smallest 1.27).
- Under 15 min: held. Peak under 4 GB: wrong, the double-double singular solve took 5.89 GB.
