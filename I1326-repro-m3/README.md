# I1326-repro-m3: solutions 2 to 4 at D = 4 solved again with a second program from solution_harmonics.csv

Machine: macbook-air-m3 (arm64 macOS). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Script: solver/newmath/restart_harmonics.py (branch wip/i1326-repro, with restart_dd.py, restart_periods.csv,
restart_functions.csv). It needs the second program's files (--solver=DIR: cone4d.py, shoot.py, shoot2.py, null4d.py).
Those are in no repository, so they are not here either; inputs.sha256 gives their digests and the data file's.

- logs/: one log per run; done.txt lines are a run's name and exit code. logs/final2/ holds the data checks and the
  controls of the final script. logs/void/ holds runs that were stopped (solution 4) or replaced.
- logs/weak/: s4_N256.log is the float64 Jacobian against double-double central differences along its weakest
  directions at solution 4 (scripts/weak.py). test_s2_refine.log is the --refine option on solution 2.
- logs/s4_N256_refine_stopped.log: solution 4 with --refine=24, stopped after one step that did not converge.
- states/: the solver's states (z, and zl for the double-double low part). s4_N256_stage8.npz is the state at the end
  of the cut stages at solution 4; it is not a solution. tsvd_4_192*.npz are earlier cut stages on N = 192.
- scripts/: the queue scripts as run, weak.py, the earlier trial scripts tsvd.py and tsdd.py, and the graph script.
- forecast.md: forecasts written before the long runs, with their scores. periods.svg: the periods per grid.
