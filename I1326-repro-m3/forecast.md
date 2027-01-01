# Forecast, written 2027-01-01 15:38 UTC, before any solve

Start: the referee's multiple shooting (shoot2.py) fed only from solution_harmonics.csv.

| item | forecast | chance |
|---|---|---|
| data test without a solver: march the center data outward, compare with what the cone data give | agree to 1e-6 for solutions 1 and 2 | 70 % |
| solution 2, period | within 1e-8 of 7.6963085225 | 90 % |
| solution 3, period on three grids | within 1e-7 of 11.3249723454 | 75 % |
| solution 3 from period +-0.1 % | same root | 75 % |
| solution 4, period | within 1e-5 of 15.0115190519 | 55 % |
| float64 enough (movement per unit residual x 1e-14 below 1e-6) | yes | 85 % |

Time: 3 to 5 h of the 8 h.

Added 17:49 UTC (solution 3 runs, two queues, 2 threads each):
- s3 N 128 (l0 1e-3) ends at -1.89e-3 from the file, N 176 (l0 1e-3) at -2.2e-6, N 152 at -2.3e-4, N 224 at -4e-10, as in the earlier round (95%).
- shift 1.001 and 0.999 on N 152 return to the N 152 root within 1e-9: 60% (Newton from the data start is fragile). On N 224: 60%.
- time: both queues done by 19:30 UTC.

Added 18:11 UTC (solution 4, N 256, from the data file, 2 threads):
- converges from the data start: 55%. If it does, |period - 15.0115190519| < 1e-5: 70%. Time 60 to 90 min.

Added 18:49 UTC (truncated-SVD Newton; planted test on solution 3 N 128 passed):
- solution 4 from the data: N 192 reaches |R| < 1e-8: 70%. N 256 ends within 1e-4 of 15.0115190519 in float64: 60%, within 1e-5 after double-double: 45%.

Added 19:18 UTC (before the runs with --cuts in the script; 30-120 min):
- solution 3 from the data at N 128 ends at 11.323079335 (the continued root): 80%. At N 176 at 11.324970138: 85%.
- solution 3 at N 224 from the start shifted by 0.999 (failed without cuts) reaches 11.324972345: 75%.
- solution 4 at N 256 from the data ends within 1e-5 of 15.0115190519: 45%.

Added 19:43 UTC:
- solution 4 at N 288 from the data, second grid, 60-100 min: agrees with N 256 within 1e-7: 45%; within 1e-5: 65%.

## Scores, written 2027-01-01 21:49 UTC

| forecast | chance | outcome |
|---|---|---|
| data test agrees to 1e-6 for solutions 1 and 2 | 70 % | no: the march misses the cone field by about 2e-4 |
| solution 2 within 1e-8 | 90 % | yes: -1.6e-9 on N 152 |
| solution 3 within 1e-7 on three grids | 75 % | yes: N 200, 224, 256 |
| solution 3, same root from +-0.1 % | 75 % | yes on N 152 and N 224, but 0.999 on N 224 needed the cut stages |
| solution 4 within 1e-5 | 55 % | no |
| float64 enough | 85 % | no: solution 3 moves up to 6e10 per unit of residual |
| time 3 to 5 h | | no: over 6 h |
| (17:49) N 128 (l0 1e-3) ends at -1.89e-3 | 95 % | no: -5.4e-2 |
| (17:49) shift returns to the N 152 root; on N 224 | 60 %; 60 % | yes; yes with cut stages |
| (18:11) solution 4 converges from the data start | 55 % | no |
| (18:49) N 192 reaches 1e-8 | 70 % | only in cut stages, not as a solution |
| (19:18) N 128 and N 176 reach the continued roots | 80 %; 85 % | yes; yes |
| (19:18) N 224, shift 0.999 | 75 % | yes |
| (19:18) solution 4 at N 256 within 1e-5 | 45 % | no |
| (19:43) N 288 agrees with N 256 | 45 % to 1e-7 | not decided: neither converged |

The forecasts for solution 4 and for float64 were too high. Newton's convergence from the data was worse than forecast on every hard case.

Added 21:51 UTC (solution 2 on finer grids, 5-10 min):
- N 176 and N 200: cone radius within 2e-10 of the file at N 200: 70%; period within 2e-9 of 7.6963085225: 85%.

Added 21:57 UTC. Scores of the 21:51 entry: radius within 2e-10 at N 200: no (1.6e-9); period within 2e-9: no (-6.1e-9).
- solution 2 in double-double on N 152, 176, 200 (5-10 min): the three periods agree within 2e-10: 75%; within 1e-9 of 7.6963085225: 60%;
  cone radius within 2e-10 of the file at N 200: 60%.

Scores, 22:02 UTC, of the double-double entry: the three periods agree within 2e-10: yes (1e-11); within 1e-9 of the file: yes
(1e-11 at N 152, 5e-13 at N 200); cone radius within 2e-10 at N 200: yes (7e-12).
