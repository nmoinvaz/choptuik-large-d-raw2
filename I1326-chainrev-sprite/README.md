# I1326-chainrev-sprite: the runs of the review of the log-radius solver in pieces

Machine: a Fly sprite (x86-64 Linux, AMD EPYC)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `mine/`: the reviewer's own solves (states, records, logs), named by solution, D, points in time, pieces and map.
- `st/`: the two series states the runs start from.
- `resid64_*.csv`, `resid64_*.log`: the equations' residual at the reviewed states in 64 digits.
- `forecast.md`, `review_prev.py`: the forecasts written before the runs, and the comparison with the earlier review.
- `tables_x6.csv`, `cut_all.log`, `faults.log`: the tables of the last coefficients, the cuts and the planted faults.

The review is notes/LOW_D_CHAIN_REVIEW.md of the main repository.
