# I1326-conecheck-macm3: stored periods of solutions 4, 6 and 8 re-solved with more points at the light cone

Machine: macbook-air-m3
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`forecast.md` was written before any solve.  The solves are `solver/inner_conv/log_chain.py solve ... --exact` of the
code repository.

- `tool/run.sh`, `r1/`: the known case (solution 6 at D 8 with 84 cone points).  Only that solve counts in `r1/`
  (`r1/VOID.md`).
- `tool/sched.py`, `r2/`: the control and the rows, 90 to 110 cone points, up to three solves at once.
- `tool/gate.py`: the pass test of the known case and of the control.
- `tool/table.py`: the table of stored and new periods.
- `tool/back.sh`, `tool/back.py`: the return tests, into `r2/back_points.jsonl`.
- `tool/rule.py`: the cone points needed, from the records of this repository.
- `r2/table/`: `table.py`'s output.  `r2/cone_rule.csv`, `.txt`, `_mutate.txt`: `rule.py`'s output and its control.
