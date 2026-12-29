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
- `s110/`: solution 110, its row (`ladder_inf_high.csv`), the states of the leap (`n110_M97`), of the step in M
  (`n110_M105`) and of the step in J (`n110_Jup`), gzipped, with the solver's logs (`x110.txt.log` is the leap's) and the
  start of the leap (`start110.txt.gz`).
- `s125/`: solution 125 the same way (`x125.txt.log` is the leap's, words 7,4). `n125_M105_stopped.log` is a first run of
  the step in M that was stopped after 2 Newton steps, while its step was still large; the rerun on the same words
  converged. `chain_125.sh` ran the steps in M and J.
- `s150/`: `x150_8_5.txt.log` is the leap on words 8,5, started 2026-12-29 17:39 UTC, which stopped in its second step
  with a part too large for 5 integer words. `start150.txt.gz` is its start.
- `chain_150.sh`: solution 150 on words 8,6 from 21:05 UTC, with one more integer word on the same stop;
  `ladder_timed` records each solve's CPU time. `chain.log` is the chains' log up to that start.
