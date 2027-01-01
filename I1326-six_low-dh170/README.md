# I1326-six_low-dh170: flow solves of solution 6 below D = 4, their light ring tables and the ring searches

Machine: dh170-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 (task #1335). Code: branch
`wip/i1326-six_low` of choptuik-large-d (`solver/newmath/flow_period`, `flow_period.py`, `flow_rings.py`, `flow_ends.py`,
`flow_ends_sixth.py`). Commands: `flow_period.py table DIR --write` for the periods, `flow_rings.py table SOL OUT.npz` and
`flow_rings.py ring OUT.npz --csv=FILE --append` for the rings, `flow_ends_sixth.py fit` and `plot --check` for the ends.

| folder or file | what it holds |
|---|---|
| `runs/rN/s6_<D>_<start>.log` | one log per solve of `flow_period solve`: `G1` (first grid), `G1_hup`, `G1_hdn` (h moved by +-0.003), `G2` (second grid). A solution counts only if its log ends in SOLVED |
| `runs/rN/s6_<D>_<start>.txt` | the solutions. `r1` is the known case at D 4, `r2_void_poly_start` and `r3_void_shift` are starts that stalled |
| `runs/rN/chain.log` | the chain scripts' line per D: rc, SOLVED or not, period, seconds |
| `rings/s6_<D>_G1.npz`, `_G2.npz` | the metric tables of `flow_rings.py table` |
| `rings/net_*.log`, `guess_*.log` | the ring searches (`flow_rings.py ring`); `selftest*.log` and `validate*.log` are the reader's controls |
| `rings/s6_rings*.csv` | the ring rows those searches wrote; the merged rows are in `solver/newmath/flow_rings.csv` of the branch |
| `in/` | the three `flow_period` csv files of the branch before this task's rows |
| `forecast.md` | the forecasts, written before the runs, and their scores |
| `controls.log`, `repo_checks.log`, `table_acc2.log` | exit codes of the checks and their controls; the acceptance table of `flow_period.py table` |
| `acc2/` | the SOLVED logs and solutions that table read |
| `scripts/` | the scripts that ran them (`chain.sh`, `g2*.sh`, `rings_run*.sh`, `rings_g2.sh`, `acc.sh`, `merge_*.py`, `stage_raw.sh`) |
| `REPORT.md` | the report |
