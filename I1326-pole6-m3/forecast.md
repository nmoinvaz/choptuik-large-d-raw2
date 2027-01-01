# Forecasts (#1326, solution 6 at the center)

## F0. Task's forecasts, written 2027-01-01 08:36 UTC before any run

| id | forecast | probability |
|---|---|---|
| F1 | solution 6 at D 4, 4.5, 5, 6, 7: residue is 1/sqrt(D-1) within 1e-3 | 85 % |
| F2 | its K = delta sqrt(F+ F-) is within 0.6 % of that of solutions 2 to 5 at the same D | 75 % |
| F3 | area of one reversal on the light cone is 2 arcoth sqrt(D-1) within 1e-5 at D 4 | 80 % |

## F4. Reader, known cases (same time)

center_pole.csv has no solution 5 row below D 6, so the task's case (solution 5 at D 4) is not in both programs.
Known cases instead: solutions 3 and 4 at D 4, solution 5 at D 6.25 and 7, flow state against .rts state.
Forecast: delta and residue agree within 1e-4 at all four (70 %).

## Scores, 2027-01-01 09:03 UTC

| id | p | result | from |
|---|---|---|---|
| F1 | 85 % | held on the finest grid of each D: largest 7.3e-4, at D 4 grid 3. The coarser grids at D 4 miss 1e-3: 6.7e-3 and 2.2e-3 | chk_score.log |
| F2 | 75 % | held: largest 0.33 %, at D 7 against solution 3 | chk_score.log |
| F3 | 80 % | held: -6.7e-6 at D 4 on all three grids | chk_score.log |
| F4 | 70 % | failed: delta within 2.2e-5 at all four, but the residue misses by up to 1.2e-2 at D 4 (flow grids too coarse at K delta 16 and up) | chk_known.log, chk_residue.log, chk_tails.log |
