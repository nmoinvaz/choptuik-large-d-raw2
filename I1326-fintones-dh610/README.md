# I1326-fintones-dh610: runs of the averaged finite-D tones (forecast logs, score and twin logs, high rows, check logs)

- Machine: dh610-fedora (x86-64 Linux), venv with python-flint 0.9.0, numpy, scipy, mpmath, gmpy2.
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
- Code: solver/newmath/mode_tones_finite.py (branch wip/i1326-fintones); note notes/MODE_TONES_FINITE_D.md.

Commands (from solver/newmath, one thread each, `nice -n 10`):

- `forecast*.log`, `run_forecast*.sh`: `forecast` runs, J 60, 90 and 120 (the CSV is mode_tones_finite_forecast.csv).
- `score_run*.log`: `score` (mode_tones_finite_table.csv). `twin_run.log`, `twin_dots_run.log`: `twin` and `twin_dots`.
- `high/high_float.*`: `high --ks=6,8,10 --xs=0.1,0.2,0.3,0.35,0.4`; `high/high_arb_*`: the same with `--arb=1` for
  k 12 to 20 (`--x0=0`, one x per file); `high/merge.log`: `merge --in=<those CSVs>` (mode_tones_finite_high*.csv).
- `checks/check_<mutation>.log`, `checks/check_summary.txt`: `check` and each `--mutate=` control (`run_mutations.sh`).
- `ablate_s3_D24.log`: `ablate` (J 30, M 15; not converged, no split quoted). `forecast.md`: forecasts and their scores.

`review/`: the checks of the review (29 December 2026). `avg_*`: `mode_tones_finite_check.py avg` and its controls. `k2` to `k4`, `k3n`, `m4a`, `m4b`: its `full` on 8 families, N 56, 44, 72 and 88. `copies_*`: its `copies`. `stk*`: the stack of `mode_tones_finite.py` at other sizes. `checks/`: `check` and its ten controls again. Home folders in the logs are written as ~.
