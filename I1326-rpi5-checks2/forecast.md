# Forecast

## multidouble build and the 37 rows, written 2027-01-01 01:34 UTC
- Build of multidouble 10.8.0's Python package, one cargo job, nice 19: 5 to 20 min, peak under 2 GB.
- The 37 rows, one at a time, ulimit -t 300 each: 20 to 90 min wall. Result: 20 or more of the 37 pass;
  the rows that need hpkernel, rustkernel, Block12 or the octo kernel still fail.

## Score

- multidouble build: 4 min 28 s wall, 1.24 GB max RSS, exit 0. Below the forecast range of 5-20 min.
- The 37 rows: the batch of 49 rows took 13 min (01:43-01:56 UTC), below the forecast 20-90 min. 30 of the 37 passed
  (forecast: 20 or more). Missing hpkernel and rustkernel: 2, as forecast. The Block12 row failed, as forecast.
- check_numbers.py --selftest without the runner's 300 s limit: 7 min 28 s, exit 0 (not forecast).

## all rows still marked fail, run again at 66ec5f85c, written 2027-01-01 03:29 UTC
- 89 rows, one at a time: 12 to 20 min wall. The two must-fail --check rows and the start_cover_M2 selftests pass.

Score: the rerun took about 15 min (forecast 12-20). The must-fail `--check` rows and the `start_cover_M2` selftests
passed, as forecast.
