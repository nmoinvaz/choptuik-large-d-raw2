# I1326-pole6-m3: logs of solution 6 at the center and of each solution's departure from the exact reversal

Machine: MacBook Air M3, 2027-01-01. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Written by the commands of notes/CENTER_POLE_SIXTH.md section 5 (center_pole_sixth.py, reversal_panels.py). The states
read are those of choptuik-large-d-raw at c88f06e8e and of this repository at e9c09059b.

- forecast.md: the forecasts written before the runs, and their scores.
- read_r1.log, read_r2.log: the center readings, before and after solution 6's third grid at D 5.
- chk_*.log: center_pole_sixth.py known, residue, tails and score, and each with its mutation.
- states_r1.log: stopped on solution 1's M 96 state at D 3.5, which fails the clock check. states_r2.log: the full run.
  states_dim.log: its mutation.
- check*.log, table.log: reversal_panels.py check with its mutations, and table.
- clean_*.log: the same commands rerun from a fresh extraction of the two commits, before the report.
