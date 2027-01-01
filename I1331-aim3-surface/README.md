# I1331-aim3-surface: starts next to solution 3 at D = 12, strength and aim tuned together

Machine: surface-laptop-4 (Windows 11).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branch `wip/i1331-aim3` of choptuik-large-d, `solver/matter/aim_three.py` (docstring: the commands) and
`aim_tune.py`; notes/AIM_THREE.md.

## Layout

| folder or file | what it holds |
| :-- | :-- |
| `refs/` | reference states of solutions 1, 2 and 3 on J = 60 and 80 with their half-echo maps |
| `cone/` | the series states on outgoing null cones |
| `runs/`, `runs_f64/` | the double-double and float64 borders at margin 1.4 (`runs_f64_m12/`: margin 1.2) |
| `void/` | void borders: r1, r2 from aim_tune's rational continuation, r3 with a domain too small |
| `known/` | the known case from solution 2 |
| `scan/` | float64 runs at many strengths |
| `ctrl/`, `ctrl12/` | float64: starts of 10^-2 at margins 1.4 and 1.2, the held end point (names ending `_aim`), wide searches (`_deep`) |
| `q/`, `q12/` | float64: the second tuned number (share of mode 2) at margins 1.4 and 1.2 |
| `logs/` | driver logs, the output of `check` and of each of its mutations, the scripts that ran the queues |
| `forecast.md` | forecasts written before the runs, and their scores |

Each border folder has `border.json` (the search), `lo.npz` and `hi.npz` (the two sides, the state at every zero).  The CSV files of
notes/AIM_THREE.md are made from them by the command in that note's Reproduce section.
