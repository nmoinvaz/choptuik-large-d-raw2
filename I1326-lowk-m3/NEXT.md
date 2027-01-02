# Next for I1326-lowk-m3 (machine macbook-air-m3, written 2027-01-02 06:05 UTC)

## What runs (08:43 UTC)

All detached; none needs a session.  `caffeinate` keeps the machine up.  Logs are under `~/Source/out-lowk`.

| folder (under `new`) | omega | l | J, harmonics | log | what happens at the end |
|---|---|---|---|---|---|
| w10.00_m41 | 9.996 | 6.5 | 480, 41 | new/m41.log | `after_m41.sh` compares with 33, appends to `readings.txt`, pushes |
| w10.00_h | 9.996 | 6.8 | 700, 33 | new/h10j.log | `auto.py` (id in `auto.pid`) reads it and pushes |

Stop rules: 30 Newton steps a call; CPU time 6000 s (m41) and 20000 s (auto.py's solves); auto.py starts nothing after
12:00 UTC.

This folder stays in choptuik-large-d-raw2.  New raw folders go to choptuik-large-d-raw3, cloned at
`~/Source/choptuik-large-d-raw3`.

Restart the runner: `nohup ~/Source/venv-1274/bin/python ~/Source/out-lowk/auto.py >> ~/Source/out-lowk/auto.log 2>&1 &`.
A solve whose NPZ exists is not run again.  One that failed is reported in `auto.log` and not retried.

Stop rules: 30 Newton steps per solve, 20000 CPU seconds per process, and the runner ends everything at 12:00 UTC.

## Solves that gave nothing

- 11.438, l 6.7, J 800 with 5 fraction words (h11g.log, and diag/j800.log, a logged copy of it): the Newton step
  stops falling near 0.02 after 6 steps.  A precision floor.  Rerun with 6 words, above.
- 11.438, l 7.0, J 900 (h11h.log): ended by hand to free a thread.  Its first 6% step in |Y00| diverged, and it was
  retrying with 3%.  It had not reached J 900 with a solved state.

## How to read a result

From `solver/inner_conv` of branch wip/i1326-lowk: `low_k.py low FILE.npz`. The line gives omega, l, J, M, the S/S0
range, periods, powers, middle S/S0, ln_K, pm, slope, turns_K. No line means fewer than 0.6 periods of powers have
S/S0 <= 0.72: J is too small.

A good reading at these omega has ln_K flat (slope near 0) and turns_K near -0.25, as at omega 9.049 and below.

## What is known

- 9.996, l 6.35, J 600, walked from solution 36: ln_K 4.6414 +- 0.0046 (scatter of the fit), turns -0.256, slope -0.15.
  A normal reading, within the forecast for the walk being at fault (4.8 +- 0.3, turns -0.25 +- 0.02).
- 9.996, l 6.5, J 600, first walk: ln_K 13.72, slope -1.6, turns +0.05.  Not a normal reading.  Do not quote it.
- The J 332 and 445 solves, J 480 at 9.996 and J 600 at 11.438 only hold the state: S/S0 stays too large.

## What comes next

1. Read the block `# 41 against 33 harmonics` in `readings.txt`.  Exit 1 (they differ): the l 6.5 readings are void,
   and l 6.35 and 6.42 need the same check.  Exit 0: too few harmonics is not the cause.
2. ln_K at 9.996: l 6.35 reads 4.64, l 6.42 reads 4.80, l 6.5 reads 13.72; l 6.7 at 11.438 reads 29.8.
3. At l 6.35 and 6.42 ln_K arches by 0.25 over S/S0 0.52 to 0.72, so these cannot test an l term of 0.05.
4. At J 332 the states at l 6.5 are not resolved in harmonics; use J 600 states, or more harmonics, before larger l.
