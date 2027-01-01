# I1326-shellD-dh370: the reversal shell of solutions 3 to 6 at D 3.5 to 7, read from the flow metric

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 (branch wip/i1326-shellD).

- `rows/LABEL.txt`: output of `flow_shell.py row` for one state (LABEL is s<solution>_<D>_<grid>); `tables.sh` and `rows.sh` are the
  commands that made the tables and the rows. `solver/newmath/flow_shell.py table rows/*.txt` makes flow_shell.csv and flow_shell_states.csv.
- `tab/s5_3.5_G2w10.npz`: the only metric table kept (flow_rings.py table --w0=-10 --nc=480); the others (33 tables, 228 MB)
  are rebuilt from the solutions by `tables.sh` in about 12 minutes on one thread.
- `states.txt` and `inputs_sha.txt`: the solution files read (walk states of I1326-flow-low-mm5, I1326-flow6-mm5, I1326-five_low-dh370).
- `frac/`: the cut sweep (row --frac, table --frac) for solution 5 at D 3.5 and 3.7; RESULT.txt says it changes no distance.
- `forecast.md`, `REPORT.md`, `stage_raw.sh`, `logs/`.
