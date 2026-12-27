# I1326-s6log-macm3: solution 6 by collocation in a logarithmic radius

Machine: macm3 (M3 Air), 4 threads. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-s6-log` of choptuik-large-d, `solver/inner_conv/log_colloc.py` as at f1d087a73, unchanged.
Python: `venv-1328s4`.

- `st/s6.jsonl`: one record per solve. `st/s6_*.npz`: the solved states.
- `logs/`: the output of each command.
- `probe.py`, `probe.sh`, `probe_all.sh`, `probe.jsonl`, `logs/probe_*.log`: the first Newton step, its place in the
  radius, the smallest singular values and damped steps; tables in `probe_table.md` (`probe_table.py`).
- `vec.py`, `vec.sh`, `vec/*.npz`: the eight smallest right singular vectors at D 12 (solutions 4 and 6); `probe.py`
  gained a `keep` argument and a main guard for this.
- `overlap.py`, `overlap_table.md`, `logs/overlap*`: angles of the smallest vector to the time shift, dx/dD and
  |U - 1|^p, with controls. `logs/overlap_table_without_gam.md` is a wrong first run (Jacobian without the bend).
- `cone.jsonl`, `cone_table.md`: the exponent p at the cone and two loss measures (`cone_exponent.py`, `cone_table.py`).
- `sweep_table.md`: the sweep in N at D 12 and 11 (`sweep.sh`, `diag4.py`, `sweep_table.py`).
- `forecast.md`: forecasts and scores. `RESUME.md`: where the work stands.
- The first start is the series state `s6_D20_M57_J450_a0.062.txt` of the #1326 series walk (copied to `seeds/`).
