# I1335-sph2-dh170: forecast, written 2026-12-31 03:55 UTC before the first run on solution 2

Number of growing modes (Re lambda > 0) for each type, l and D, with the reason. Written from the stored tables
(waves_higher_rates.csv, vector_waves_ends.csv, round_edges_summary.csv) and notes/WAVES_HIGHER.md. Scored in REPORT.md.

Known inputs:
- Test field on solution 2 (waves_higher_rates.csv): one growing mode at D 4.13 for l = 2 (+0.271) and l = 4 (+0.073);
  growth ends at D 4.607 (l = 2) and 4.190 (l = 4). l = 3 is not tabled; it ends between them.
- Solution 1: the metric-coupled scalar type ends 0.42 above the test field at l = 2 (D 3.973 against 3.55).
  The vector type ends 0.07 below the test field at l = 2 (3.479 against 3.551).

| type | l | D 4.13 | D 5 | D 5.93 |
|---|---|---|---|---|
| scalar (metric-coupled) | 2 | 2 | 1 | 0 |
| scalar | 3 | 2 | 0 | 0 |
| scalar | 4 | 1 | 0 | 0 |
| test field | 2 | 1 | 0 | 0 |
| test field | 3 | 1 | 0 | 0 |
| test field | 4 | 1 | 0 | 0 |
| vector | 2 | 1 | 0 | 0 |
| vector | 3 | 1 | 0 | 0 |
| vector | 4 | 0 | 0 | 0 |

Why:
- Test field: the tabled rates and ends above. At D 4.13 l = 4 is 0.06 below its end, so its rate is small (+0.07).
- Scalar type: the coupling to the metric raised the end on solution 1 by 0.42 at l = 2, so on solution 2 the end of l = 2
  moves above the test field's 4.607, to about 5. Solution 2's spherical modes (three growing near D 4) are the source of the
  extra mode at D 4.13; the coupling is weaker for larger l, so l = 3 keeps two and l = 4 one.
- Vector type: it follows the test field with a slightly lower end, so l = 4 is already past its end at D 4.13.
- Nothing grows at D 5.93 (every end found is below 4.7).

Confidence: the test field rows are tabled; the scalar and vector rows are guesses (about 50%).

## Added 2026-12-31 09:47 UTC, after launching the D 3.93125 runs and before any iteration result

Scalar type at D 3.93125, x_min 0.0016, one run per l, each about 1.5 to 2.5 h (4 processes, 33k steps per half echo, 150 s
per iteration at D 4.13 and the same here). Forecast: l = 2 has 3 or more growing kept modes (the ring end of solution 2 is
near 3.3, so the rates are larger than at 4.13), l = 3 has 2 to 3, l = 4 has 2. Confidence about 50%.

## Added 10:10 UTC, score of the D 3.93125 first runs (x_min 0.0016)
l = 2: four growing modes found, none passes the constraint bar at x_min 0.0016 (best M_t 5e-3), so the kept count is 0; the
forecast of 3 or more kept is not scored until the x_min 0.0008 run ends. l = 4: two kept (+0.461, +0.314), forecast 2, hit.

## Added 11:19 UTC, before the D 3.93125 x_min 0.0004 runs (l = 2 and 3), each about 90 to 120 min
At x_min 0.0008 the l = 2 modes +0.6348 and +0.3145 have M_t 3.1e-3 and 2.0e-3 (0.0016: 4.9e-3 and 5.0e-3), and the l = 3 mode
+0.5347 has 1.1e-3 (unchanged). Forecast: at 0.0004 M_t of the l = 2 modes falls below 1e-3 (they are physical, as at D 4.13),
the l = 3 mode +0.5347 stays near 1e-3. Confidence 50%.

## Added 12:56 UTC, before the D 3.93125 dxi 0.014 runs (l = 2 and 3, x_min 0.0016), about 40 to 60 min
Result of the x_min 0.0004 runs: M_t of the marginal modes is the same at 0.0016, 0.0008 and 0.0004 (l = 2: 3.1e-3 and 2.0e-3;
l = 3: 1.1e-3), so the floor is not set by x_min (forecast of a fall below 1e-3 missed). Forecast for dxi 0.014: M_t falls by
a factor 2 or more (grid-limited floor), 50%.
