# I1326-s1011low-mm5: solutions 10 and 11 walked below D 56 with the double-double series solver (#1326)

Machine: macmini-m5-pro. 2026-12-26.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Solver: `solver/inner_conv/ladder_newton_n.cpp` of main 8504e0040, `clang++ -O3 -march=native -std=c++17 -DDDNUM` with gmp
and mpfr. Walk: `solver/inner_conv/series_low_a.py` of `wip/i1326-s89-low` (c8f79ea63). Start states: folder `I1326-s10-win2`
of the first raw repository, `nodes10/` and `nodes11/`. `control/` holds the D 56 solves from the D 57.1163 states, `walk10/`
and `walk11/` the walks (the states of counted points only).
- walk10, D 44: the point first taken at M 65 J 400 is in walk.jsonl.superseded; it was redone at M 73.
- walk11_d50: D 50 of solution 11 again at M 73 J 400, since its J step at J 360 was 9.99e-7. It replaces the walk11 point.
- walk10, D 38: first taken at a 0.0316 with a J step of 5.0e-7 (walk.jsonl.superseded), redone at a 0.036.
- From D 41 (11) and D 38 (10) on: a raised by 0.0004 per unit of D, cap 0.044, lead-in at M 33, J 340.
- From this point the solver stops Newton at a step below 1e-7, not the 1e-6 the walk script passes: a solve whose last step was
  2.7e-7 to 7.8e-7 ended at |R| 3.5e-12 to 4.5e-11, over its own 1e-12 bar, and wrote nothing (solver.log of walk10, D 38, and
  walk11, D 44). The 1e-12 bar is unchanged.
- Solution 11 from D 38 on: the M step at D 38 was 6.1e-7 at M 73, near the 1e-6 limit. series_low_a_topM.diff lets the M redo
  reach M 89 (the script stops at M 81), and D 38 was redone at M 81 (the M 73 line is in walk11/walk.jsonl.superseded).
- walk10_a: ascan walks the D 35 and D 32 states of solution 10 up to a 0.044 (Delta moves by under 3e-8); also/ holds those states,
  which the walk takes as guesses (--also). Below D 32 (10) and D 35 (11) the guesses come from the states above with no
  lead-in (--leadM=0): the lead-in at M 33, J 340 did not converge or landed on another root (run.log, rejected.jsonl).
- walk11, D 30: first taken at J 820 with a J step of 5.6e-7 (walk.jsonl.superseded), redone at M 89 J 860.

From 2026-12-26 22:08 UTC: the top M of the script copy is 97 (`series_low_a_topM.diff`, the whole change), the walks take
`--Jmax=1600`, and the solver wrapper `ladder_tol.sh` (copy here) stops a walk when a point is over 3600 s or a solve used
more than 10 GB, and records each solve's time and peak memory.

The checks that fired, and what each was, are in `checks.md`.

Solution 11 at D 24 is not a counted point: the 3600 s limit stopped the walk before the step in a. Its solves are in
`walk11/d24_solves.csv`: at M 97, J 1600 Delta is 3.398575376291, the M step from 89 is -3.4e-8 (from 81 to 89 it was
-2.0e-6) and the J step -3.1e-10.

Solution 10 at D 20 (Delta 3.839196209321, M 89, J 1760, 4246 s): the steps pass (M -1.4e-7, J -4.1e-9, a 8.9e-12),
but leave-one-out with points above only misses by 6.2e-6, so `rows` writes no row. A point below D 20 would test it.
