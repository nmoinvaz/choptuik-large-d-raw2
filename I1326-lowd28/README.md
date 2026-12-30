# I1326-lowd28: records and logs of the log-radius solves of solutions 4 to 11 at low D

Machine: mm5, dh170, dh370, dh610, macm3, win2, surface-laptop-4 (one folder each)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `*_points.jsonl`: one record per finished point, with its steps and start test.
- other `*.jsonl`: one record per solve.
- `log/`: the logs. Programs: `solver/inner_conv/log_chain.py`, `log_inputs.py`, `log_colloc.py`.
- `keepchain.py LEVEL ...` runs log_chain.py with the start kept down to LEVEL of its largest coefficient (1e-36 here).
- `startdiag.py`, `rough.py`: the error and the coefficients of a predicted start.

The rows are in `hp/data/points_log_s4.csv` and `points_log_s6_s11.csv`. The states follow in a later folder.

`states/`: the solved states of solution 6 at D 7.4, 8 at D 11.6 and 11 at D 20.5, 20 and 19.5 (three sizes each) and 7 at D 9.3 (four sizes), read by `solver/inner_conv/log_colloc.py`.
