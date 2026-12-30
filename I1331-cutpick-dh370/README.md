# I1331-cutpick-dh370: runs of one_strength.py, collapse tuned in one strength at D = 12

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Code: `solver/matter/one_strength.py` on branch `wip/i1331-cutpick` of choptuik-large-d.

- `in/`: the cones and start brackets the task gave (s1_b, s1_c, s2_a, s2_b, s2_c, `cone_run.py`).
- `r1/`: step 1 in float64, six variants (J 60/80/100, c .25/.125, d .025/.05/.1). Void for exact comparison: the
  float64 side function is noise below 1e-8 in p.
- `r2/`: double-double with a side function that cut at .052 (void: it converged on where peak 6 crosses .052).
- `r3/`, `r4/`: solution 1 in double-double, side below .02 = fade, above .1 = collapse; r3 with the cone of the ray stage,
  r4 with the cone traced again from r3's history.
- `r5/`: float64 ray stage of solution 2's three families and their cones.
- `r6_void_cap300k/`, `r7_void_cap150k/`, `r8_void_reopen/`: solution 2 in double-double, void (step cap too high and
  too slow; the reopen stage refused a stalled end as a side).
- `r9/`: solution 2's three families in double-double, tuned.
- `w2/`: probes (one run per line; `cmp2.py` compares float64 and double-double crossings).
- `scripts/`: the launchers (`dd1.sh ROUND TAG BASE LO HI CONE TOL`).
- `forecast.md`: forecasts written before runs and their scores.

Commands are in the first lines of each log and in `scripts/`.

## Later rounds

- r9: solution 2 double-double fixes (final). r10 to r14: plain-pulse side-flag tries (void). r15: plain pulse, light-ray edge, `--high=0.7 --ocol=0.7` (final), with J 60, J 100 and c .125 variants.
- r20: the step-capped ends of solution 2 at a cap of 900000 steps (`scripts/long_ends.sh`).
- r16, r17: `one_strength.py check` and its mutations (r17 final). r18: untuned p = 0 runs of solution 1. r19: untuned p = 0 runs of solution 2.

Round 2 (from 2026-12-30 23:00 UTC): r21 is float64 and r22 double-double, both the u* shift test of solution 1's data at
p = 0 (`one_strength.py drift`, `--aim=2`), with `checks.log` and the selftest logs in r22. The u* error does not set the
drift. Nothing else of round 2 was run.
