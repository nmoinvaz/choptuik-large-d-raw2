# I1326-centercorr-sprite: the first correction of the echoing wave's center

Machine: a Fly sprite (x86-64 Linux); `rerun/` on dh370-fedora (x86-64 Linux).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: what was expected, written before the runs.
- `hier/`: the ten runs of `solver/inner_conv/limit_center.py hier` in four parts, with their logs.
- `check_*.log`, `mut_*.log`: `limit_center.py check` on eight states and its five controls. `final_*.log`, `start.log`: the other commands.
- `law_table_*.log`, `table_tail.csv`, `gaps_center.txt`: the period law with the correction, with and without the tail's term.
- `cmp_low.csv`, `conv_N.log`: the comparison at small S, and the number of points.
- `rerun/`: `derive`, `check`, the `law` tables and seven controls. `rc.txt` lists the exit codes, 1 for each control. The `law`
  tables equal the committed ones byte for byte. `hier03.csv` repeats the 40 rows of theta_0 = 0.03 and differs only in the last column,
  a mean that is zero, by 1.4e-15.
