# I1335-edges-win2: the D where each out-of-round shape starts to grow, by a second program

Machine: desktop-pc (Windows 11). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: branch `wip/i1335-edges` of choptuik-large-d, `solver/newmath/round_edges.py` (its docstring has the commands),
note `notes/OUT_OF_ROUND_EDGES.md`. The tables are on that branch; this folder has the logs, the forecasts and the
first program's runs.

The states of solution 1 are not here. They are in the raw-data repositories and in `hp/data/lowD_states`; the table
rows name each state file.

## Contents

| path | what it holds |
|---|---|
| `forecast.md` | forecasts written before the runs, and their scores |
| `logs/` | the output of every run of `round_edges.py` and of the lint checks; a `void` run is marked in its name |
| `scripts/` | the shell scripts that started the runs |
| `holes1/` | `scalar_waves.py` at D 4.25 to 6, l = 3 and 4: logs and rate tables |
| `blind1/` | `scalar_waves.py` at l = 5, D 3.55, and l = 10, D 3.5 |
| `void/` | tables of runs that were replaced, kept |

## Commands

From the root of the code checkout, one BLAS thread, lowest priority:

    python3 solver/newmath/round_edges.py run SET --states=DIR,DIR --procs=N   # SET: two edge blind vary holes holesj other forms second
    python3 solver/newmath/round_edges.py edges
    python3 solver/newmath/plot_round_edges.py
    python3 solver/newmath/round_edges.py check [--mutate=coupling|cone|start|form]
