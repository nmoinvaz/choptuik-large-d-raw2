# I1326-flowcheck-win2: periods of solutions 1 to 5 at D 3.2 to 8 from the flow program, solve by solve

Machine: desktop-pc (Windows), at lowest priority, one thread a solve.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The tables made from these files are `solver/newmath/flow_check*.csv` on the code branch `wip/i1326-flowcheck`, and
`notes/FLOW_CHECK.md` there has the commands.

| folder | holds |
|---|---|
| `pilot`, `s2c`, `t1`, `ctl` | float64 pilot, moved starts, controls; `ctl` also the double-double controls (`_dd`) |
| `all1` | float64 solves of solutions 1 and 2 |
| `ddB` | first double-double pass of solutions 4 and 5 (the solution 5 records were carried into `dd3`) |
| `dd3` | double-double solves of all states: a record (`.json`) per state, a log per solve, the second grid's solutions |
| `dd3/walk` | logs of the walks in D |
| `bump` | double-double starts with H changed (Gaussian at X 0.3): 0.1 % and 1 % bumps, a 1 % factor |
| `bump_void` | the same with a Gaussian at X 0.5 that reaches the cone, stopped before its end |
| `finer` | four states on a third grid with half the time step |
| `logs` | the queues' logs, the summary and the checks with their mutations |
| `forecast.md` | forecasts written before the runs, with their scores |

Files of the float64 program (`in/flow`) and the stored states are not here. Start files and the first grid's solutions
are not kept.
