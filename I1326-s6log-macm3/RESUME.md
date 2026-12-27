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
  (N 64); table 3.0824 (`logs/diag4_m29n*.log`).
- 23:52 The exponent p of |U - 1|^p at the cone (`cone_exponent.py STATES_DIR cone.jsonl`, control `--mutate=kappa`
  exits 1; table `cone_table.py > cone_table.md`, control in the next item). Re p = (D/2 - 2 + g)/(1 - g),
  g = mean of gamma uE on the cone, derived in the docstring. It gives 12.33, 9.12, 13.01 at the author's 12.3, 9.1,
  13.0. Solution 6: 15.75 (D 11), 16.44 (D 12), 21.53 (D 20), 27.93 (D 31).
- With all rows in `cone_table.md` neither N^p nor the approximation error of |U - 1|^p separates working from
  failing: D 11 at N 48 has N^p 1e26.5, below the working 1e26.7 of solution 5 at D 10, and fails.
  `cone_table.py` exits 1; `--mutate=nosweep` (the recipe cases alone) exits 0, where N^p does separate.
- The 23:44 reading "radius under-resolved" was wrong: the smooth start's radial tail at N 36 is 4e-12 or less.
- `cone_exponent.py` reads two states extracted with `git show origin/main:` from choptuik-large-d-raw:
  `I1326-lowd-mm5/series/s3/states/s3_D7.3_M33_J1900.txt.gz` (gunzip it) and
  `I1326-s5low-dh610/walk21/states/s5_D10_M65_J3230.txt`. No solution 3 state at D 6 was found.
- 00:16 N sweep at D 12 and 11 done (`sweep_table.py SOLUTIONS_CSV > sweep_table.md`, control `--mutate=period` exits
  1). No N reaches solution 6. The series start has residual 2.5e-5 (D 11) and 8.7e-6 (D 12), and the first Newton step
  is 1.3 to 17.5. D 11 at N 64 and 88 ends on solution 4; D 12 at N 48 ends near solution 5.
- STOPPED under the task's second stop rule. No point made, so no `points_log_s6.csv`. The radius in pieces comes from
  the solver's author through t5; do not use the branch tip before t5 says so.
- Not run: the size of the first step for a working case, and where in the radius the large step sits at a solution 6
  start.

## Rules for a point

An M step and a step in N, each below 1e-6; a return from a start at least 1e-5 off; `leave` all positive; steps in
ln(D - 3) of at most 0.2; uend 1.3 only from states of the same map, else 1.2 first. Report each point's miss against
the prediction from the 6 nearest rows, with the sum of the weights.

## First-step probe (00:18 to 00:31 UTC, done)

- `probe_table.md` holds the tables. Solution 4 at D 12 (M 41, N 48 and 64) converges from a first step of 1e-3 or
  less. Solution 5 at D 10 (M 41, N 64) fails like solution 6 (first step 1.86); the note has it working at M 57.
- The big step sits inside U = 0.5, not at the cone. At D 12, N 64 solution 6's smallest singular value of the
  row-scaled Jacobian is 1.7e-28 (solution 4: 3.6e-23), and the whole first step lies along that one vector.
- The float64 SVD failed its own check (noise level); `probe.py --svd` now uses double-double inverse iteration.
  Control `--mutate=left` exits 1.
- Not tested: what the smallest vector is (time shift, family direction or other). Nothing built.

## Overlap test (00:32 to 00:43 UTC, done; the task ends here)

- `overlap_table.md`. Solution 6's smallest vector (D 12, N 64) is 77 degrees from the time shift and 28 degrees from
  dx/dD (random smooth fields: at least 55). Solution 4's: 76 and 49 degrees (49 is at the random maximum).
- |U - 1|^p does not single it out: the state itself projects 0.977 on that span.
- The solver has row scaling only, so overlaps are Euclidean in its unknowns.
- With the bend `gam` the time shift is d/dtheta minus (beta2 h gam' / H) U d/dU. A first run left `gam` out of the
  Jacobian; the check R J t against the shifted residual failed on it.
- Controls, all exit 1: `overlap.py vec --mutate=harmonic`, `--mutate=control`, `--mutate=gam`.
- t5: do not start anything until they write.
