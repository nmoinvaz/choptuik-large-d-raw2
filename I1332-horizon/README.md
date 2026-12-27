# I1332-horizon: echoing solutions 1 to 11 followed from the past light cone to the Cauchy horizon

Machines: macmini-m5-pro (mm5), macbook-air-m3 (macm3), dh610, dh170, desktop-pc and surface-laptop-4, 27 December 2026.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332
Program: solver/cauchy/outer_patch.py (`outer_patch.py` here is the version run). Its table is solver/cauchy/data/cauchy_horizon.csv.

- `runs/SOLUTION_D_POINTS.csv`: the end of each run that the table holds, with its options (points, bits, orders, first step, end).
- `logs/MACHINE/`: the logs of the runs on four of the machines, runs that stopped or were left out included. A run is left out
  when its constraint or its tail misses the bar, or when it has too few points and no second grid agrees.
- `lists/`: the options of the runs in each queue (`g1` to `h2`).
- `cone_all.csv`: the data on the past light cone that the runs start from, in the form of solver/cauchy/data/cone_data.csv.
- `early/MACHINE/`: the lists and logs of the first runs, which read stored solutions directly: `st/` (solution 1) and `sol/` (the
  others). 27 dimensions of the table have their starting data only there.

More runs, on finer grids, are added when they end.
