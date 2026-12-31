# I1335-whytwo-win2: why the two-lobed distortion of solution 1 starts to grow at D = 3.973

Machine: desktop-pc (Windows 11, Python venv, float64, one BLAS thread).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/why_two.py` and `plot_why_two.py` on branch wip/i1335-whytwo of choptuik-large-d; its docstring
has the commands. Tables are in that repository; this folder holds the logs, the forecasts and the throwaway probes.
Input states are not copied: `I1335-oldpuzzle-mm5/in/` and `I1332-horizon/st/` here, `I1231-macm3/inputs/` of
choptuik-large-d-raw, and `hp/data/lowD_states/` of the code repository.

    python3 why_two.py <lobes|dpath|branches|window|step|shift|shifterror|five|ends|accuracy|split|couple|predict|check> \
        --in=DIR --d5=DIR --mid=DIR

- `forecast.md`: each forecast, written before its run, and its score.
- `final_*.log`: the controls rerun on the final code, with their exit codes in `final_exits.log`.
- `<command>.log`: the run of that command; `check_*.log`, `mut_*.log`: the controls; `cone_check.log`: cone_match.py.
- `probe*.py`, `probe*.log`, `conv_*.log`, `prof.py`: throwaway probes used to find the cause of a failure.
- Void, kept as run: `lobes1*.log`, `*_round1.csv` (fixed integration step), `split.log` and `split2_void_d1e-3.log`
  (predictor and difference step), `predict.log` (crash), `checks_exit_void_bar_one.log` (a constant was missing),
  `ends_void_slow.log`, `window_void_slow.log` (stopped as too slow), `shift_void_3.96_strays.log` (at D 3.96 the path
  strays to another root).
