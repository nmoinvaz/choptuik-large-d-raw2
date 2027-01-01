# Forecast (written 2027-01-01 07:25 UTC, before the runs over 10 minutes)

| run | what | predicted time | predicted result |
|---|---|---|---|
| exrev_dump.py, windows 1,40,105,128,140 | rows of 5 windows from cone_defect.walk | 30-60 min (load 16 on the machine) | json of about 10 MB |
| exrev_defect.py, window 128, 3 times x 6 angles, 40 steps | my residual at ellipse points | 2 s per step ... 5 min per point at load 16; 90 min | max below the note's 9.6e-27, about 1e-27 to 1e-26 (the bound is a sup over the ellipse and all times, my values are at 18 points) |
| exrev_tail.py k 401, dt 0.0051, n 460 | accurate orbit, half echo | 10 min | closing error 1e-3 or below; sup of v(T) 1e-7 to 3e-6, below 5.4e-6 |
| exrev_tail.py k 401,450 n 520 dt 0.0025 | finer orbit | 40 min, 1 process | same, 450 about 2e-9 to 1e-8 |

Peak memory: the tail run about 0.4 GB per process (n 460 matrices, 4 vectors), the defect run about 0.2 GB, the dump 1 GB. Three
processes at most: 2 GB.

## Update 07:39 UTC, claim A on window 128
exrev_defect.py windows.json --windows 128 --us 0,1 --angles 5 --steps 30: predicted 20 min (34 s per point at N 320 steps 20, about 3x for N 400 steps 30 at load 16, 10 points);
predicted result: max |res_q| 1e-28 to 5e-27 below the note's 9.6e-27 (my values are at 10 of the ellipse's points, its bound is a sup over all of them), PASS, truncation of my series at the tips must stay below 1e-28.
Window 40 and 105, 140 after that (same settings), 10-20 min each.
