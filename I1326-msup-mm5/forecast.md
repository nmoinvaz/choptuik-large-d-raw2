# Forecasts (times UTC)

Started 2027-01-01 09:34, cap 4 hours (13:34).

## 1. hp release builds, old and new pins, low-memory recipe, 2 jobs each, side by side
Forecast: 25 min each; largest process under 4 GB; both succeed.

## 2. highm_check ref, scaled, jets, lu with their controls, old then new, 2 threads each, two checks at a time
Forecast: 40 min per pin set; old passes against the md900 reference files; new gives the same hashes.

Score 1: both builds succeeded in 1599 s and 1600 s (26.7 min; forecast 25). Largest process 13.6 and 13.7 GB (/usr/bin/time -l, log/build_*.log), forecast under 4 GB: wrong, and over the 8 GB limit. Later builds run one at a time.

2. hp checks, old and new side by side at 2 threads each: 25 min per set; all seven exit as wanted on both; logs equal apart from times. (10:07)

3. cargo test of hp (dev-o1), old pins: build 10 min, tests 15 min, all pass, largest process under 8 GB. (11:15)

## forecast 4, written 12:05 UTC (rtshoot and hp tests on the new pins)
- hp cargo test, new pins, 2 build jobs: done by 12:30; 69 pass, 11 ignored, as old.
- rtshoot, old then new release build and tests: done by 12:25; all tests pass; largest process < 4 GB.
- forecast 3 (hp tests, old pins): build 378 s and 3.5 GB against 10 min and < 8 GB; tests 833 s against 15 min; 69 pass, 11 ignored.
- forecast 2 (hp checks): about 65 min per set against 25; all seven exits as wanted; logs equal apart from times and the venv path.
forecast 4 scored: hp tests on the new pins 69 passed, 11 ignored (forecast the same), in the window; rtshoot builds and tests all passed, done by 12:37 against 12:25 forecast, largest process 3.48 GB under 4 GB.
