# Forecast, written 2026-12-31 18:59 UTC, before any solve

"Moves" = the new period minus the stored one, at the same M with at least 90 points on the light cone's piece.
p is from log_chain.py exponent on each row's state. Cone = points on the cone's piece of the stored row or of the
state it comes from ("all" = a single piece over the whole radius).

| solution | D | M | cone | p | moves > 1e-8 | > 1e-7 | > 1e-6 | why |
|---|---|---|---|---|---|---|---|---|
| 6 | 8.25 | 137 | 47 | 13.8 | yes | yes | no | stored step in points 4.6e-7 |
| 6 | 8.5 | 129 | 48 | 14.0 | yes | no | no | step in points 6.1e-8 |
| 6 | 8.8 | 113 | 44 | 14.2 | no | no | no | step in points 5.6e-10 |
| 6 | 9.1 | 105 | 43 | 14.4 | yes | no | no | step in points 1.5e-8 |
| 6 | 9.7 | 89 | 39 | 14.8 | no | no | no | no step stored; cone above the walk's rule |
| 6 | 10.5 | 81 | 37 | 15.4 | no | no | no | no step stored; cone above the walk's rule |
| 6 | 11 | 81 | 64 | 15.8 | no | no | no | step in points 6e-10 |
| 4 | 5.62 | 109 | 41 | 7.4 | yes | no | no | long period, no step stored |
| 4 | 5.75 | 109 | 41 | 7.6 | yes | no | no | long period, no step stored |
| 4 | 6.6 | 81 | 38 | 8.4 | no | no | no | step in points 2.7e-9 |
| 4 | 7 | 81 | all, 164 | 8.7 | yes | yes | no | step in points 1.6e-7 |
| 4 | 7.5 | 73 | all, 148 | 9.1 | no | no | no | step in points 2.4e-9 |
| 4 | 8 | 65 | all, 124 | 9.5 | no | no | no | step in points 9.7e-9, close to 1e-8 |
| 4 | 8.5 | 65 | all, 116 | 9.9 | no | no | no | step in points 5.7e-9 |
| 4 | 10 | 57 | all, 96 | 11.0 | no | no | no | step in points 2e-12 |
| 4 | 12 | 57 | all, 84 | 12.3 | no | no | no | step in points 3e-10 |
| 8 | 15.5 | 113 | 77 | 22.8 | no | no | no | not blind: the 100-point state given with it is 4.8e-10 away |
| 8 | 16.2 | 105 | 71 | 23.3 | no | no | no | as D 15.5 |

Tail ratio after: below 1 with 90 points in all rows; solution 8 at D 15.5 (ratio 10 at 77 points) is the doubtful one.

## Known case and control (solution 6, D 8, M 161, pieces 3x29, 3x28, 3x27 and the cone's, cut 0.4)

| run | start | cone | forecast period | minus stored 7.927955356294 | seconds | peak GB |
|---|---|---|---|---|---|---|
| known case | r6 state, 1.6e-8 off | 84 | 7.9279553590 | +2.7e-9, passes | 2000 | 16 |
| control | 55-point state, 1.5e-6 off | 60 | not within 1e-8 | above 1e-7 | 3600 | 13 |

The 84-point value is what the run on the other machine gave (I1326-lowd28/win2/c8.jsonl), so the known case is a
repeat, not a blind test.

## All rows

54 solves (base, M + 8, 10 % more points inside), about 8 h after the two runs above, peak under 16 GB.

## Score of the known case, and a second forecast (2026-12-31 20:49 UTC)

Known case (r1/known.jsonl, r1/log/known_84.log): period 7.9279553589863, +2.69e-9 (forecast right), 6113 s (forecast
2000, wrong by 3x: about 1.6 cores are busy), 16.5 GB peak (forecast 16). Tail ratio 5e4 at 84 cone points, so "below 1
with 90 points in all rows" is wrong near D 8.

Now: up to three solves at once (tool/sched.py), 110 cone points for solution 6 at D 8.25 to 8.8, 106 for its other
rows, 90 for solutions 4 and 8; M + 8 only for rows that move.

| what | forecast |
|---|---|
| control (60 cone) | not within 1e-8, ends 2026-12-31 22:30 UTC |
| solution 6, all rows at the stored M | ends 2027-01-01 03:00 UTC, tail ratio below 1 at D 8.8 and 9.1, doubtful at 8.25 |
| all 18 rows at the stored M | ends 2027-01-01 07:00 UTC |
| point steps and M + 8 steps | only part of them before 12:00 UTC |

Control (r2/control.jsonl), scored 2026-12-31 21:31 UTC: 7.9279563607864, +1.00e-6 from the stored period (forecast:
not within 1e-8, above 1e-7: right), 2456 s (forecast ends 22:30, ended 21:30), 11.7 GB peak.

## Score (2027-01-01, from r2/main.log, r2/back.log and r2/table/table.csv)

| what | forecast | came out |
|---|---|---|
| rows, thresholds 1e-8, 1e-7, 1e-6 (54 calls) | as in the first table | 49 right, 5 wrong |
| 6 at D 8.5, moves > 1e-8 | yes | no, 5.5e-9 |
| 6 at D 8.8, moves > 1e-8 | no | yes, 1.5e-8 |
| 6 at D 9.7, moves > 1e-8 | no | yes, 8.5e-8 |
| 4 at D 7, moves > 1e-8 and > 1e-7 | yes, yes | no, no, 7.7e-11 |
| tail ratio of 6 at D 8.8 and 9.1 below 1, 8.25 doubtful | | all three below 1e-24 |
| solution 6 at the stored M | ends 03:00 UTC | ended 00:38 UTC |
| all 18 rows at the stored M | ends 07:00 UTC | ended 01:08 UTC |
| point and M steps | part of them before 12:00 UTC | all, ended 04:05 UTC |
| peak of one solve (first forecast) | under 16 GB | 17.4 GB, wrong |
