# I1326-low5-mm5: the fifth echoing solution below D 6.25 in the shooting form

Machine: mm5 (Mac mini)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `r1/`, `r2/`, ...: one folder per round. `start_<D>.rts` is a log-grid state converted by `conv.sh`, `<D>.rts` the
  solved state, `<D>.log` the solver's log. `VOID.txt` marks results not to be used.
- `conv.sh OUT M NODES NPZ...` converts, with `solver/rt/log_to_rt.py`. `solve.sh THREADS DIR D START` solves with
  `rtshoot newton`. `drive.sh` runs `solver/rt/rt_low.py`.
- `inputs.sha256`: the log-grid states that were converted.
- `forecast.md`: the forecasts, written before the runs.
