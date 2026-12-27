# Report: solution 4 by log_colloc.py, one piece, D 7.5 and 7, check at D 6.6

Run 26 Dec 23:00 to 27 Dec 01:55 UTC on dh610-fedora, 3 threads, nice 8, load 13 to 22. The tool is unchanged
(branch wip/i1326-s4-log, from f1d087a73). Every number below is in check_values.txt, made from st/s4.jsonl.

## Results

| D | M | N | Delta | M step | N step | s (last solve) | peak GB | status |
|---|---|---|---|---|---|---|---|---|
| 7.5 | 73 | 148 | 6.321292761693 | -1.5e-8 | +4.1e-9 | 388 | 4.96 | row |
| 7 | 89 | 172 | 6.908310122054 | +3.7e-8 | -3.3e-8 | 848 | 9.31 | row |
| 6.6 | 81 | 184 | 7.481069818599 | -1.41e-6 (73 to 81, N 172) | -1.9e-8 (N 172 to 184, M 81) | 687 | 8.87 | check value, no row |

D 6.6 has no row: its M step is above 1e-6 and M 89 was not run (memory order of the coordinator).
Rows are in hp/data/points_log_s4_low.csv (branch wip/i1326-s4-log, 42bedc167).
The field `leave` is positive in every solve (least value 0.041 at D 6.6, 0.044 at D 7, 0.047 at D 7.5).

## Comparisons with the solver in pieces (values given by the coordinator after my rows were written)

| D | here | pieces | here minus pieces |
|---|---|---|---|
| 7.5 stored value (note) | 6.3212927617 at M 73 N 148 | 6.321292761727 | -3.4e-11 (limit asked 1e-8) |
| 7 | 6.908310122054 (M 89, N 172) | 6.908310122774 | -7.2e-10 |
| 6.6 | 7.481069818599 (M 81, N 184) | 7.4810697943 (M 73, steps not done) | +2.43e-8 |

My D 6.6 value at M 73 N 172 is 1.46e-6 above the pieces' M 73 value; at M 81 it is +2.4e-8. Both are check
values. The differences at D 6.6 are within the M step (1.4e-6) that this run left open.

## Forecast, scored (forecast.md)

| item | forecast | result |
|---|---|---|
| D 7.5 repeat within 1e-8 | yes | yes, 3.4e-11 |
| solves per point | 3 to 5 | D 7.5: 4. D 7: 8 (one failed start, below). D 6.6: 4 |
| seconds | 2.5 times the note's | 4.2 times at D 7.5 (388 s against 92 s); load 13 to 22 |
| peak GB at D 7.5 | 5.5 | 4.96 |
| D 6 and D 5.5 | planned | not run (stopped by the coordinator at D 6.6) |
| first miss of period rule | D 6 or lower | not tested |

## Failed start

D 7, M 49 N 120, first start from the states at D 8.5, 8 and 7.5 (step 0.118 in ln(D - 3)): not solved, Newton's
step 64 after 2 steps, least `leave` 0.0025. The walk went back halfway to D 7.2426 (solved, start off by 4.8e-4),
then D 7 solved from it (start off by 1.5e-3). Cause unknown. Rule 7 gives N 134 at D 7 against the coarse 120, so
the grid is a suspect, but D 7.2426 solved at the same M 49 N 120, so it is not shown. One failed start; no stop.

## Faults and notes

- The first walk (D 7.5) was started twice by mistake and both ran from 23:01 to 23:26 UTC (README). The seconds of its
  first three solves and its duplicate lines in st/s4.jsonl come from that. The CSV row of D 7.5 carries
  seconds_all 1762, which includes it.
- The walk's end of D 7 went to M 89 N 172, law 10.9 GB, real 9.31 GB, because aim 1e-7 asks for steps below 1e-7 and
  the walk adds M and N until they are. Noted to the coordinator before it ran.
- No change to log_colloc.py is suggested. A walk option to cap the sizes by the memory law would have stopped D 7 at
  M 81 N 160, whose steps (+2.0e-7 and -3.1e-7) are below 1e-6 and make a row.
