# I1326-readme-m3: runs for notes/ANC_README.md (the family paper's data file read by a stranger)

Machine: macbook-air-m3

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-readme of choptuik-large-d (solver/newmath/march_from_center.py, march_start.py, flow_period).
Starts and solutions are flow_period files (D = 4).

- anc.log, controls.log, off6.log, points.log: the march and its controls.
- start1.txt to start3.txt, sol1_* to sol3_*, solve1_* to solve3_*: solutions 1 to 3 from the data file.
- fine4_M256_p20.txt (the start of solution 4), solve4f_* (first 10 steps), solve4g_* (the rest), sol4b_* (solved),
  constraint4_*.log, summary4.py, summary4.txt.
- fine5*, fine6*, solve_fine5*, solve_fine6*: solutions 5 and 6, not solved.
- start4.txt to start6.txt with 192 points: the solver cannot evolve them (exit 101).
- The *_d18* files are starts with a degree-18 fit next to the cone. They are bad starts and say nothing.
- void1/ (not copied) held first starts that every Newton step rejected.
- forecast.md: forecasts and scores.
