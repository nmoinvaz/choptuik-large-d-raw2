# Where the work stands (times UTC)

Task #1326: solution 6 with `log_colloc.py`, from D 20 down. Stop at 14 GB, at two failed starts with a known cause,
or at 2026-12-27 06:00.

- Code: worktree `~/Worktrees/choptuik-large-d/wip-i1326-s6-log`, branch `wip/i1326-s6-log`, from f1d087a73.
  Output table `hp/data/points_log_s6.csv`, made by `log_colloc.py rows`.
- Raw: this folder. Push from the worktree `~/Source/choptuik-large-d-raw2-push` (branch `push-macm3`, push
  `HEAD:main`), with this folder copied in.
- Run: `./run.sh NAME SECONDS log_colloc.py-arguments`, from anywhere; output in `logs/NAME.log`.
- Diagnostics (import log_colloc.py unchanged): `diag.py`, `diag2.py` (where the start residual and first step come
  from), `diag3.py` (first step for several settings), `diag4.py` (residual before each Newton step),
  `sweep.sh` (diag4 over a list of N).

## State

- 23:30 D 20 at M 57, N 112, series seed: not solved (`logs/d20.log`).
- 23:35 D 31 at M 49, N 112: not solved (`logs/d31.log`).
- 23:44 D 20 at M 29: the period moves with N: 3.830 (N 36), 3.390 (N 40), 3.022 (N 44), near 3.069 and wandering
  (N 64); table 3.0824 (`logs/diag4_m29n*.log`). The radius is under-resolved.
- 23:52 The exponent p of |U - 1|^p at the cone (`cone_exponent.py STATES_DIR cone.jsonl`, control `--mutate=kappa`
  exits 1; table `cone_table.py > cone_table.md`, control `--mutate=label` exits 1). Re p = (D/2 - 2 + g)/(1 - g),
  g = mean of gamma uE on the cone, derived in the docstring. It gives 12.33, 9.12, 13.01 at the author's 12.3, 9.1,
  13.0. Solution 6: 15.75 (D 11), 16.44 (D 12), 21.53 (D 20), 27.93 (D 31).
- N^p separates the working cases (at most 1e26.7) from the failing ones (1e30.6 and up). The approximation error of
  |U - 1|^p does not: D 20 at N 36 has 4e-13 and still went to a wrong root.
- The 23:44 reading "radius under-resolved" was wrong: the smooth start's radial tail at N 36 is 4e-12 or less.
- `cone_exponent.py` reads two states extracted with `git show origin/main:` from choptuik-large-d-raw:
  `I1326-lowd-mm5/series/s3/states/s3_D7.3_M33_J1900.txt.gz` (gunzip it) and
  `I1326-s5low-dh610/walk21/states/s5_D10_M65_J3230.txt`. No solution 3 state at D 6 was found.
- Now: N sweep at D 12 and 11, M 41 (`sweep.sh`, forecast F2), approved by t5. Stop after it.

## Rules for a point

An M step and a step in N, each below 1e-6; a return from a start at least 1e-5 off; `leave` all positive; steps in
ln(D - 3) of at most 0.2; uend 1.3 only from states of the same map, else 1.2 first. Report each point's miss against
the prediction from the 6 nearest rows, with the sum of the weights.
