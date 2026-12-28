# I1335-grid: logs, forecasts and small states of the grid solver for the non-spherical scalar-type modes of solution 1 (D = 4 to 10, and D = 55 to 67.74 by series)

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB), session of 2026-12-28. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code `solver/inner_conv/mode_scalar_grid.py` (and, for the series rows, `solver/inner_conv/mode_scalar.py`), note `proof/A_all_modes_scalar_grid.md`, table `solver/inner_conv/data/mode_scalar_grid.csv`.

- `logs/`: one log per command of the note (flat, bgcheck, translation, modes, deltacheck), each with its control; `logs/exit.log` has the exit codes. Names: `NAME.log`; `*_norm`, `*_angular`, `*_coupling`, `*_gauge` are controls that must exit 1.
- `mode_scalar_grid_raw.csv`, `mode_scalar_grid_raw3.csv`: the rows `modes` appended (l = 2 at the production sizes; l = 3 and D = 4 at (30, 44) with `--all`), before `merge`; `mode_scalar_grid.csv` is the merged table (a copy of the one in the repository).
- `logs/explore/`: the logs of the exploratory runs (exp1 to exp15, scans of Nx, M, beta and the Hermite rows K) that led to the settings; `scripts/` has their shell scripts.
- `ref/`: the series route (mode_scalar.py) at D = 67.74217, 60.0056 and 55 from `conv.py go` (states `first_*.npz`, logs, CSVs, scripts `run_ref*.sh`).
- `scripts/`: the shell and Python scripts that made the logs (`stepD.py`, a Newton step in D from the D = 6 state, did not move: |F| = 1.1 at every iteration, no state at D = 7 was made).
- `forecast.md`: forecasts with their scores. The background states are the ones of `~/ingrid` (not copied: up to 0.4 MB each): d4hm_D4.0000_M96, lift1231_D5.0000_M96, lift1231_D6.0000_M96, lift1231_D8.0000_M96, up_D10.0000, bench_D30.0688_M32, up7_D40.0201, up14_D60.0056, up70_D67.7422 (all `.npz`).
- `exit.log`: the exit code of each command; the D = 4 l = 2 run in the production list (`modes 2 D 4 ... exit 143`) was stopped by hand, its place taken by the `D4_seed*` and `d4_seed_trend` runs; `modes 3 D *_all` failed once (a bare `--all` option) and were run again.
- `logs/second-machine/`: the note's checks and the l = 2 rates at D 8 and 6 rerun on a second machine (dh610, x86-64 Linux, 20 threads); `all.log` has the exit codes with the wanted ones, `n8.log` and `n6.log` the rates (the same as in the table).
