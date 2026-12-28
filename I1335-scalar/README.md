# I1335-scalar: logs, small states and run scripts of the scalar-type mode computations (first solution l = 1 to 6, D = 70 to 10000; second solution l = 2, 3, 4)

Machine: sprite (x86-64 Linux, 8 cores, 8 GB), session of the scalar-type task, 2026-12-27 and 2026-12-28.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/inner_conv/mode_scalar.py` of branch wip/i1335-scalar. Table: `solver/inner_conv/data/mode_scalar.csv`. Note: `proof/A_all_modes_scalar.md`.

| files | what |
|---|---|
| `table.log`, `md.txt` | the table of the first solution (l = 2, 3, 4, 6; D = 10000 to 200) and the output of `mode_scalar.py md` |
| `low_<l>_<D>.log/.csv`, `lowdiag_2_<D>.*` | l = 2, 3 at D = 150, 100, 70; l = 2 at D = 50, 45.05 whose control failed (diagnostic only, no rate) |
| `translation_*.log`, `bgcheck_*.log`, `flat*.log`, `resid_*.log`, `sizes_l2.log`, `dense_vs_shift.log`, `final_exit.log` | the controls and tests, and the exit codes of their runs |
| `B_*.log/.csv`, `second_*.log`, `partB_exit.log` | second solution: l = 2, 3, 4 at D = 10000, l = 2 at D = 2002, l = 1 controls at several M |
| `forecast.md`, `forecast2.md` | forecasts written before the runs, with their scores in forecast.md |
| `run_*.sh` | the scripts that ran the jobs one at a time under `ulimit -v 5000000` |
| `states/<folder>__<name>.npz` | the states used (8 to 10 KB each), by their source folder: `states_low2` (first solution D = 150..45.05, M 17, J 46, from the coordinator), `states_low3` (J 64), `states_low4` (M 25), `states2`, `states2b`, `states3`, `states3b`, `states_M19`, `states_M23` (second solution, made with `conv.py go` from `second_inf.npz`) |

First-solution states D = 10000 to 200 are the task's `first_*.npz` (not copied). Start times: `start1.txt` and `start2.txt`.
The wall clock jumped by 7 hours on 2026-12-27 at about 17:04 UTC, so times in logs after that are off; elapsed seconds are right.

- `second/`: twelve of these runs repeated on another machine (Apple M3, arm64, numpy 2.5.4, scipy 1.18.1), from the same states: `rv.py` runs them, `rc.txt` has the exit codes.
  Both mutations and the control at D = 50 fail, the rest pass. The rates agree to 4e-6 (l = 2, D = 100 and 70), 4e-4 (l = 3, D = 70), 2e-4 (second solution, l = 2) and 5e-5 (l = 3).
