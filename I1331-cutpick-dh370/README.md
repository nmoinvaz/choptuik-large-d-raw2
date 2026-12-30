# I1331-cutpick-dh370: runs of one_strength.py, collapse tuned in one strength at D = 12

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Code: `solver/matter/one_strength.py` on branch `wip/i1331-cutpick` of choptuik-large-d.

- `in/`: the cones and start brackets the task gave (s1_b, s1_c, s2_a, s2_b, s2_c, `cone_run.py`).
- `r1/`: step 1 in float64, six variants (J 60/80/100, c .25/.125, d .025/.05/.1). Void for exact comparison: the
  float64 side function is noise below 1e-8 in p.
- `r2/` on: the same in double-double, one folder per round.
- `scripts/`: the launchers (`dd1.sh ROUND TAG BASE LO HI CONE TOL`).
- `forecast.md`: forecasts written before runs and their scores.

Commands are in the first lines of each log and in `scripts/`.
