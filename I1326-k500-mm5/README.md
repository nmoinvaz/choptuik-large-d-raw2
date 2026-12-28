# I1326-k500-mm5: echoing solutions above 100 at D = infinity, word sizes, rounding floor and solves (#1326)

Machine: macmini-m5-pro. 2026-12-28.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-k500` of the code repository; the solver binary is built from its commit 16f846fea.

- `floor/`: one Newton step at each size of fixed point on solutions 50, 75 and 100. `floor.sh N STATE` and `floor2.sh`
  made the states (gzipped here) and the logs. `ladder_climb.py floor floor/floor{75,100}.log` reads the logs.
- `nosolve/`: the start that a leap gives solution 100 from states up to 60, 70 or 80, against the solved state, with no
  solve (`nosolve.py`, output `nosolve.txt`; control `--mutate=state` in `nosolve_mut.txt`).
- `tests/`: finite D and fault checks of the wider words (`tests.sh`), and the controls of `ladder_climb.py high` on a
  made-up log (`high_tests.txt`, `chain_fake.log`).
- `sizes/`: words, M, J, hours and memory forecast for solutions above 100 (`forecast.py`).
- `chain_high.sh N:NEAR ...`: the runs, one solution at a time, with `words.txt`; `timing.sh`: one step at 4, 8 and 12
  threads; `forecast.md`: the forecasts written before the runs.
