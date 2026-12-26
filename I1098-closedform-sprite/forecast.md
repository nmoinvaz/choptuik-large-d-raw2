# Forecast (2026-12-26 22:42 UTC)
Run: integer_relations.py run integer_relations.csv --procs=4 --random=200. 273 (basis, digits) controls, ~15 s each at 200 random numbers: ~17 min on 4 procs, ~5 min for the 819 real rows.
Result: no accepted relation; every planted truth recovered; random control 0 accepted; a few near misses in the random control (~0.001 x 200 x 273 = about 50 by the formula).
# Forecast 2 (22:55 UTC): same run after the pslq retry fix; expect the same 818 none + the Delta_4 A4 near miss, 0 accepted, a few algebraic random disagreements near t = 1, 2; ~15 min.
