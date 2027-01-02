# Next for I1326-lowk-m3 (machine macbook-air-m3, written 2027-01-02 06:05 UTC)

## What runs

`~/Source/out-lowk/auto.py`, detached, with `caffeinate`. It waits for each solve, reads it into `readings.txt`, and
pushes the NPZ, `readings.txt` and this file to this folder (`push.sh`). Three solves at once, one thread each:

| folder (under `~/Source/out-lowk/new`) | omega | l | J | log | wall time, estimate |
|---|---|---|---|---|---|
| w10.00_f (from solution 36) | 9.996 | 6.35 | 600 | h10h.log | done by 06:20 |
| w10.00_g (from w10.00_f) | 9.996 | 6.5 | 600 | h10i.log | 20 to 30 min after a slot frees |
| w10.00_h (from w10.00_g) | 9.996 | 6.8 | 700 | h10j.log | 30 to 45 min after that |
| w11.44_e | 11.438 | 6.7 | 800 | h11g.log | done by 06:40 |
| w11.44_f | 11.438 | 7.0 | 900 | h11h.log | done by 07:00 |

This folder stays in choptuik-large-d-raw2.  New raw folders go to choptuik-large-d-raw3, cloned at
`~/Source/choptuik-large-d-raw3`.

Runner log: `~/Source/out-lowk/auto.log`. Process id: `auto.pid`.

Restart: `nohup ~/Source/venv-1274/bin/python ~/Source/out-lowk/auto.py >> ~/Source/out-lowk/auto.log 2>&1 &`.
A solve whose NPZ exists is not run again. One that failed is reported in `auto.log` and not retried.

Stop rules: 30 Newton steps per solve, 20000 CPU seconds per process, and everything ends at 12:00 UTC.

## How to read a result

From `solver/inner_conv` of branch wip/i1326-lowk: `low_k.py low FILE.npz`. The line gives omega, l, J, M, the S/S0
range, periods, powers, middle S/S0, ln_K, pm, slope, turns_K. No line means fewer than 0.6 periods of powers have
S/S0 <= 0.72: J is too small.

A good reading at these omega has ln_K flat (slope near 0) and turns_K near -0.25, as at omega 9.049 and below.

## What is known

- omega 9.996, l 6.5, J 600 (walked from solution 36): ln_K 13.72 +- 0.025, slope -1.6, turns +0.05. It does not look
  like the other readings. J 480 gives 14.0 at its top 4 powers. Not to be quoted as ln K until explained.
- The J 332 and 445 solves, J 480 at 9.996 and J 600 at 11.438 only hold the state: S/S0 stays too large.

## What comes next

1. Read w10.00_f (l 6.35). About 4.8 with turns -0.25 means the l 6.5 state is another branch: compare w10.00_g with
   w10.00_e. A value above 7 means the fault is in the reading or the solve at this omega, not the walk.
2. Read the two 11.438 solves. Same test: flat ln_K near 5.1 and turns -0.25.
3. If both look like 9.996 l 6.5, solve omega 9.049 at l 6.4 by the same walk from its solution. The stored solve at
   l 6.133 reads 4.52, so a different value there would put the fault in the walk.
4. Score `forecast.md`. Its 4.80 and 5.13 are not yet confirmed.
