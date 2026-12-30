# I1335-scalarw-win2: waves of scalar type (field and metric together) on the echoing solution 1, D = 3.4 to 6

Machine: desktop-pc (Windows).  Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/scalar_waves.py` of choptuik-large-d, branch `wip/i1335-scalarw`; note `notes/SCALAR_WAVES.md`.  Its docstring has the command of
every CSV.  Python float64, numpy, scipy, sympy; one BLAS thread per process, five processes, `nice -n 10`.

- `forecast.md`: the forecasts and bars, written before the runs, and their scores.
- `run/`: the scripts that drove the runs.  `scan_jobs.py` (the list of cases), `worker.py`, `stage2.py`, then `runner2.py` and `m3.sh` (the last cases),
  `finals.py` and `finals7.py` (planted truths and controls), `build.sh` (gathers `parts/` and writes the tracked CSVs), `raw_copy.sh` (fills this folder), `check_parts.py` (every part was
  made with the state, inner radius and spacing the code now takes), `tables2.py` (the note's tables), `sample*.sh` (background samples on more nodes).
- `parts/`: one CSV and log per case, named set_l_D: the rates, the constraint residual of every mode and what was kept.  m1, m2, m3 are the sets of
  states of `SETS` in the code.  Two are not the plain run of the code: `m1_l3_D6` is the first grid only, with its three checks (the refined run did
  not finish its checks; its log is in `void/stopped/`), and `m1_l8_D3.55` is the run on spacing 0.0085 without checks.  `check_l8_D3.55_h0.01` is the
  checked run on spacing 0.01, where one constraint is just over the bar.
- `void/`: parts that were replaced, kept: made with too large an inner radius, on 240-node background samples, or before the grid-refinement rule; and
  `m1_l2_D3.85`, a run begun on the M = 64 state under the name of the M = 96 one.  `void/stopped/` has the logs of runs ended early; their grid
  levels printed before the end are used in the note for l = 8 (the constraint sizes against the spacing).
- `early/`: the planted truths of the first discretizations.
- `finals/`: the planted truths and controls, one log per command, and `exits.txt` with each command, its exit code and the expected one.  `r5/` has the
  long `rates` runs at D = 6, 5 and 4, `r7/` everything else on the final code.
- `queue/`: the logs of the runners.

The background samples themselves are not stored: `run/sample*.sh` make them from the stored states.
- `in/states/`: solution 1 at D = 3.95, 3.90 and 3.85, a new walk: `hp/lowD_highM.py` from lowDn_D4.0000_M48 and _M64, `--Ms 48,64,96 --diff_max 1e-4 --dD 0.01`.
  M = 48 and 64 are `d39b_*`, M = 96 is `d39c_*`.
