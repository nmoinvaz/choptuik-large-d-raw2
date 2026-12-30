# I1335-scalarw-win2: waves of scalar type (field and metric together) on the echoing solution 1, D = 3.4 to 6

Machine: desktop-pc (Windows).  Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/scalar_waves.py` of choptuik-large-d, branch `wip/i1335-scalarw`; note `notes/SCALAR_WAVES.md`.  Its docstring has the command of
every CSV.  Python float64, numpy, scipy, sympy; one BLAS thread per process, five processes, `nice -n 10`.

- `forecast.md`: the forecast and the bars, written before the runs, and their scores.
- `run/`: the scripts that drove the runs.  `scan_jobs.py` (the list of cases), `worker.py` (takes the next one), `stage2.py` (reruns and final checks),
  `finals.py` (planted truths and controls), `tables.py` (the note's tables), `sample400.sh`, `sample560.sh` (background samples on more nodes).
- `parts/`: one CSV and log per case, named set_l_D: the rates, the constraint residual of every mode and what was kept.
- `void/`: parts that were replaced, kept: made with too large an inner radius, on 240-node background samples, or before the grid-refinement rule.
- `early/`: the planted truths of the first discretizations.
- `finals/`: the planted truths and controls on the final code, one log per command; `exits.txt` has each command, its exit code and the expected one.

The background samples themselves are not stored: `run/sample400.sh` and `run/sample560.sh` make them from the stored states.
- `in/states/`: solution 1 at D = 3.95, 3.90 and 3.85 (M = 48 and 64), a new walk: `hp/lowD_highM.py` from lowDn_D4.0000_M48 and _M64, `--Ms 48,64,96 --diff_max 1e-4 --dD 0.01`.
