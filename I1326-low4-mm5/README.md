# I1326-low4-mm5: the fourth echoing solution followed below D 5 with the shooting solver of RT's equations

Machine macmini-m5-pro (Mac mini M5 Pro).  https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-low4 of choptuik-large-d (solver/rt/log_to_rt.py, rt_low.py, rt_control.py); program rtshoot (solver/rt/shoot).

- `start/`: the log-grid states of solution 4 mapped to shooting states (log_to_rt.py, M 96), with the converter's output.
- `solves/`: the first solves at D 5 to 6, one `.rts` state and one `.log` each.
- `s4walk/`: the walk (rt_low.py): `M<M>/<D>.rts` and `.log`, the second settings in `nodes<M>/` (`nodes128/` at D 4 to 3.8), one line a solve in `walk.jsonl`. `fine144/` holds a D 3.8 run that stopped at once, since the program has no 144 harmonics.
- `controls/`: the converter unmutated and with its four mutations `r2_*.log` (exit 0, then 1 each), and a solve started 1e-4 off (`kick_5.5`).
- `probe/`: predictor orders and noise settings tried at D 4.9 and 4.6, a kick test, `top.py` (harmonics by band); scripts and logs.
- `s4walk/coarse96/`: the walk's points on 96 harmonics with exact factors, D 4.6 and down.
- `s4walk/fine128/`, `s4walk/fine128b/`: the walk's points again on 128 harmonics (`fine128b/` from D 4.6 down); `s4walk/M128/failed_o8/`: D 4.6 from an order-8 start, not solved.
- `logs/`: the driver scripts, their output and `forecast.md`.
- `roundtrip_s3/`: solution 3 at D 10 through the same map and back to its period.

`solves/step2.py` writes `solves/step2.txt`, the periods against the stored log-grid ones.
