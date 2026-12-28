# I1326-limit-mm5: solutions 15, 20, 30 and 40 followed down in D, the blind tests of the period law

Machine: Mac mini M5 Pro.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Each folder is one walk of the series solver `solver/inner_conv/ladder` or one re-solve of its states with more harmonics or terms:

- `t15`, `t20`, `t30`: walks down from infinite D. `v15`: solution 15 on to D = 77 with a longer series.
- `r15`, `r20`, `r20b`, `r30`, `r30b`, `r40`: stored states solved again at the same D with other numbers of harmonics M and terms J.

`walk.csv`: solution, D, period, M, J, map parameter a, decades of the pivots, Newton steps, seconds. `*.txt.gz`: the states in the
solver's format (M, J, a, omega, then the coefficients). `log.txt`: the run's output. `low_dx.py`, `refine.py`: the drivers; `ladder_low.py`
in the repository is their successor. The table made from the `walk.csv` files is `solver/inner_conv/data/limit_walk_points.csv`.
Solutions 40 below D = 802 and 50 were still being solved when this folder was made.
