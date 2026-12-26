# Where the work stands (times UTC)

Task #1326: solution 6 with `log_colloc.py`, from D 20 down. Stop at 14 GB, at two failed starts with a known cause,
or at 2026-12-27 06:00.

- Code: worktree `~/Worktrees/choptuik-large-d/wip-i1326-s6-log`, branch `wip/i1326-s6-log`, from f1d087a73.
  Output table `hp/data/points_log_s6.csv`, made by `log_colloc.py rows`.
- Raw: this folder. Push from the worktree `~/Source/choptuik-large-d-raw2-push` (branch `push-macm3`, push
  `HEAD:main`), with this folder copied in.
- Run: `./run.sh NAME SECONDS log_colloc.py-arguments`, from anywhere; output in `logs/NAME.log`.
- Diagnostics (import log_colloc.py unchanged): `diag.py`, `diag2.py` (where the start residual and first step come
  from), `diag3.py` (first step for several settings), `diag4.py` (residual before each Newton step).

## State

- 23:30 D 20 at M 57, N 112, series seed: not solved (`logs/d20.log`).
- 23:35 D 31 at M 49, N 112: not solved (`logs/d31.log`).
- 23:44 D 20 at M 29: the period moves with N: 3.830 (N 36), 3.390 (N 40), 3.022 (N 44), near 3.069 and wandering
  (N 64); table 3.0824 (`logs/diag4_m29n*.log`). The radius is under-resolved.
- Next: the same N sweep at D 12, where the note expects the irregular exponent at the cone to be smaller.

## Rules for a point

An M step and a step in N, each below 1e-6; a return from a start at least 1e-5 off; `leave` all positive; steps in
ln(D - 3) of at most 0.2; uend 1.3 only from states of the same map, else 1.2 first. Report each point's miss against
the prediction from the 6 nearest rows, with the sum of the weights.
