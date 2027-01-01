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

Round 3 (from 2026-12-30 23:23 UTC), all double-double on solution 1's data, J 80, c .25, d .05, floor 1 unless named:
- r31: the six runs without radius probes. r32: the same six with `--probe=1`: a J 80, b J 120, c c halved, d d = .1, e `--aim=1`,
  f `--aim=1` with d = .1, at the tuned strength 5.1298730557e-9. r33: extras g d = .025, h d = .0125, i `--aim=1 --aimfrom=3`.
- r34: the edge aimed from the third crossing at four strengths (f' with d = .1, j p = 0, k +2.5e-9, l −2.5e-9).
  r35: its bisection from 0 to 1e-9, stopped at width 1.28e-14 (log lines `round:`). r36: both ends of that bracket in full.
- `causes_table.md` is `one_strength_causes.py` over the logs of r32 to r36; `forecast.md` holds the forecasts and their scores;
  `scripts/` holds the shell scripts of the three rounds. No drop of the peaks 5 to 7 is removed by J, c, d or the aim.

Round 4 (from 2026-12-31 02:15 UTC), solution 1's data, aimed edge `--aim=1 --aimfrom=3`, J 80, c .25, d .05, floor 1, double-double:
- r41: single runs at p = 2.5e-11, 3.5e-11, 4.5e-11 (`scripts/r4_step1.sh`). r42: the bisection from 3.5e-11 and 4.5e-11 to width 8.2e-21 and both ends in full
  (`scripts/r4_step3.sh`; `one_strength.py fix ... --ref=.0545 --band=.02 --limit=5e-12 --tol=1e-20`). The ends fade and collapse, each holds 16 half echoes.
- `audit_table.md` is `one_strength_audit.py` over this folder: the sides of the two final ends of every stored bisection (18 of 24 void).
- r43: solution 2's three families, p = 0 and +-1e-9 (`scripts/r4_step4.sh`).

r65 to r69 (2026-12-31 to 2027-01-01): end point bisection at p = 0, traced runs, notes/WHICH_SOLUTION.md 12.9.
