# Forecast

## Run 1: 573 check commands, 2 at a time, written 2026-12-31 21:52:49 UTC
- Time: 2.5 h wall (range 1 to 6 h). Worst case by the limits is about 24 h; the cap is 14 h from 21:39 UTC.
- Memory: at most 2 x 2.4 GB virtual (ulimit -v 2500000 each), 6.4 GB available at the start.
- Result: 420 or more pass, 80 to 120 controls fire, under 10 silent controls, 5 to 30 plain checks fail,
  under 40 not run here (time or memory), under 20 missing package or raw data found only at run time.

## Score

## hp/solution_sheets.py check with the one-line fix, written 2027-01-01 00:34:34 UTC
- Time: 20 to 50 min on one core (the note says under 10 min on an M5 Pro). Result: exit 0.

## check_numbers.py (wrapper without multidouble), started 2027-01-01 01:16 UTC
Forecast: 5 to 30 min, exit 0 for the checks that can import here.

Score: check_numbers 2.2 min (forecast 5 to 30), exit 1: 2 of 3306 fail, both from checks skipped for multidouble (forecast exit 0).
Run 1 score: 2.5 h (forecast 2.5 h); 355 pass (forecast at least 420), 127 plain fail (5 to 30).
