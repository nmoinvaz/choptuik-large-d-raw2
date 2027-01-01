# forecast exrig (2027-01-01 ~11:05 UTC)
H1 run (exrig_h1.py, 4 procs, 140 windows, ~117 s per window for window 1): wall 70-120 min. Every window's lower bound of 1 + s c_hat
above 0.5 (window 1: 0.979). Pivot script J=7: a few minutes per run; plain PASS, each mutation FAIL.
2027-01-01 10:53
tpart rerun plain: predicted 35 min, exit 0 (b 2.1e5, closing test FAILS at both groups); coef and nok controls with --every 28: predicted 2 min, exit 1

## Scored 2027-01-01 14:50 UTC
- H1: predicted 70-120 min and lower bounds above 0.5. Actual 88 min (5.2e3 s per shard); least lower bound 0.5648. Held.
- Pivots J = 7: predicted a few minutes; it ran 17 min and was stopped. Missed. J <= 6 pass (J = 6: 329 s).
- tpart plain: predicted 35 min; actual 51 min. Prediction that the closing test fails at both group counts: held.
- tpart controls: predicted 2 min. The window walk took 20+ min per process, and the k1 control exited 0 (missed); replaced by nocosh, exit 1.
