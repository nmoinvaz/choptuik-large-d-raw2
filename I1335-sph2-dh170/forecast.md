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
