# Checks that fired in these walks

Written by the run's `checks.sh` from each `run.log`. What the lines mean:

- `lead at M 33 J 340 ...: no solve` and `the lead-in at small M failed`: the small-M first guess diverged or did not
  converge. Below D 32 (solution 10) and D 35 (solution 11) the walks run without it (`--leadM=0`).
- `11 D 44: no solve at M 65 J 340`: the residual ended at 4.5e-11, over the solver's bar of 1e-12, because the Newton
  step stopped at 1e-6. `ladder_tol.sh` passes 1e-7 since then.
- `another root`: Delta is over 0.05 from the polynomial through the points above. The D step is halved.
- `J step ... again`, `M step ... again`: the step was 1e-6 or more; the point is redone at a larger J or M.
- `stopped before D`: the D step fell below 0.2. The walk was restarted with a larger map parameter a (`walk10_a/`).
- Leave-one-out, 10 D 26: with points on one side only it missed by -1.03e-6 (`walk10/walk.jsonl`), so `rows` wrote no
  row; with D 25 below, `rows --check` passes and the row is written.

## walk10

```
solution 10 D 38: lead at M 33 J 340 a 0.0304: no solve, exit 1, 14 s
solution 10 D 38: not taken, the lead-in at small M failed
solution 10 D 39.44: lead at M 33 J 340 a 0.0304: no solve, exit 1, 16 s
solution 10 D 39.44: not taken, the lead-in at small M failed
solution 10 D 38: J step -7.8e-06 at J 400, again
solution 10 D 35: not taken, Delta 2.384072 at M 65 J 400 is another root, 2.451931 expected
solution 10 D 32: J step +2.5e-04 at J 520, again
solution 10 D 30: lead at M 33 J 340 a 0.0372: no solve, exit 1, 93 s
solution 10 D 30: not taken, the lead-in at small M failed
solution 10 D 30.9655: lead at M 33 J 340 a 0.0372: no solve, exit 1, 72 s
solution 10 D 30.9655: not taken, the lead-in at small M failed
solution 10 D 31.4737: lead at M 33 J 340 a 0.0372: no solve, exit 1, 117 s
solution 10 D 31.4737: not taken, the lead-in at small M failed
solution 10 D 31.7345: lead at M 33 J 340 a 0.0372: no solve, exit 1, 149 s
solution 10 D 31.7345: not taken, the lead-in at small M failed
solution 10: stopped before D 31.7345, the last point is D 32
solution 10 D 30: not taken, Delta 2.642250 at M 65 J 400 is another root, 2.733357 expected
solution 10 D 30.9655: lead at M 33 J 340 a 0.044: no solve, exit 1, 37 s
solution 10 D 30.9655: not taken, the lead-in at small M failed
solution 10 D 31.4737: J step +7.9e-05 at J 460, again
solution 10 D 30: lead at M 33 J 340 a 0.045: no solve, exit 1, 244 s
solution 10 D 30: not taken, the lead-in at small M failed
solution 10 D 30.4746: not taken, Delta 2.613509 at M 65 J 500 is another root, 2.701984 expected
solution 10 D 30.718: not taken, Delta 2.599169 at M 65 J 500 is another root, 2.686335 expected
solution 10: stopped before D 30.718, the last point is D 30.9655
solution 10 D 29: M step +1.5e-06 at M 73, again
solution 10 D 27: J step +2.3e-06 at J 680, again
solution 10 D 24: not taken, Delta 3.362167 at M 73 J 840 is another root, 3.261551 expected
solution 10 D 23: J step +1.3e-04 at J 980, again
solution 10 D 23: M step -1.8e-06 at M 81, again
solution 10 D 22: J step +3.9e-05 at J 1140, again
solution 10 D 21: J step +3.1e-05 at J 1320, again
solution 10 D 20: J step +7.6e-05 at J 1520, again
```

## walk11

```
solution 11 D 47: M step +2.2e-06 at M 65, again
solution 11 D 44: not taken, no solve at M 65 J 340, exit 1
solution 11 D 45.4483: J step -2.7e-06 at J 400, again
solution 11 D 41: J step -2.7e-06 at J 460, again
solution 11 D 41: J step -6.1e-04 at J 400, again
solution 11 D 38: J step -1.2e-04 at J 460, again
solution 11 D 35: lead at M 33 J 340 a 0.0348: no solve, exit 1, 39 s
solution 11 D 35: not taken, the lead-in at small M failed
solution 11 D 36.4348: J step -2.3e-06 at J 540, again
solution 11 D 36.4348: J step -2.3e-06 at J 540, again
solution 11 D 35: lead at M 33 J 340 a 0.036: no solve, exit 1, 87 s
solution 11 D 35: not taken, the lead-in at small M failed
solution 11 D 32: lead at M 33 J 340 a 0.0369: no solve, exit 1, 70 s
solution 11 D 32: not taken, the lead-in at small M failed
solution 11 D 33.4286: lead at M 33 J 340 a 0.0369: no solve, exit 1, 182 s
solution 11 D 33.4286: not taken, the lead-in at small M failed
solution 11 D 34.1951: lead at M 33 J 340 a 0.0369: no solve, exit 1, 90 s
solution 11 D 34.1951: not taken, the lead-in at small M failed
solution 11 D 34.5926: lead at M 33 J 340 a 0.0369: no solve, exit 1, 257 s
solution 11 D 34.5926: not taken, the lead-in at small M failed
solution 11 D 33: J step -1.4e-06 at J 660, again
solution 11 D 29: J step -2.4e-06 at J 860, again
solution 11 D 27: J step -8.9e-06 at J 1000, again
solution 11 D 25: J step -1.2e-05 at J 1200, again
solution 11 D 24: J step -3.2e-06 at J 1380, again
solution 11 D 24: M step -2.0e-06 at M 89, again
```

## limits of ladder_tol.sh

```
2026-12-27 01:46 s11_D24_M97_J1600_a0.0374.txt: walk stopped, point over 3600 s
```
