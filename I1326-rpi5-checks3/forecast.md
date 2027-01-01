## run of the 99 rows (82 still failing after the period mends, 15 new on main, 2 period checks), started 2027-01-01 05:10
forecast: 15 to 25 min on one core; the two period checks pass; 80 or more of the other 82 fail again with the same line.
score (05:27 UTC 2027-01-01): 17 min (forecast 15-25); both period checks pass; all 82 fail again (forecast 80 or more).
## 19 missing-input rows with their raw files, one after another, started 2027-01-01 05:30; forecast: under 30 min, most exit 0
## 7 rows again with the staging fixed, started 05:42; forecast: under 20 min, 5 or more exit 0
  Score: ended 05:49, 6 of 7 exit 0; why_two needs more than 2 GB (peak 2147483648 bytes, oom_kill 1). Met.
## table rerun of the rows whose script changed (30 dropped + new ones), started 06:12; forecast: under 15 min, 12 or more of the dropped and new rows pass
  Score: ended 06:20, 13 of the 21 rows collected again exit 0 (the other dropped rows are no longer read as commands). Met.
