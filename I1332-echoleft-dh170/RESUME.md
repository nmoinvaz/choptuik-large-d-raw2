# Resume: #1332 echoleft (written 29 Dec 2026, dh170)

State: branch `wip/i1332-echoleft` tip 9d1d7de6b (work 6b44b1660; the last commit only adds REPORT_echoleft.md, which t5
drops). Worktree `/home/nathan/Worktrees/choptuik-large-d/echoleft`. Python `~/Source/venv-1326s5/bin/python`. Raw folder
`I1332-echoleft-dh170` in `~/Source/choptuik-large-d-raw2` (pushed). No process of mine is running.

## Open replays

Command, from `solver/cauchy`:
`horizon_rule.py replay SOL:D:M [--hi] --csv=FILE`

| Case | Result | Options tried |
|---|---|---|
| 7:31:48 | exit 1, equation left out misses by 1e-3 (s 1.476) | fewest-bits row |
| 7:34:48 | same, 2e-3 | fewest-bits (559 bits), and --hi (640) |
| 8:34:48 | same, 1e-3 | fewest-bits (589 bits), and --hi |
| 9:34:48 | same, 1e-3 (s 0.501) | --hi |
| 10:38:48 | same, 1e-3 to 2e-3 | fewest-bits (529 bits) |
| 11:34:48 | same, 1e-3 (s 0.390) | --hi |
| 2:* | not run: no cone data at D >= 17 | |

Logs: `~/Source/out-echoleft/runs/r_7a.log`, `r_7b.log`, `r_h9.log`, `r_h11.log` (copies in the raw folder `runs/`).
Solution 6 D 31, 34, 38 ran but A + B misses the run by 1.38e-3, 1.40e-3, 1.29e-3 (same at 532 and 640 bits); dropped by
the 1e-3 limit in `CONSISTENT`, not loosened.

## What I would change first

1. Read the solver's message: it says "give the run more digits (--tol, --bits, --J, --Jc)". More bits (--hi) did not
   cure it, so try `--tol` smaller and `--J`/`--Jc` larger on 9:34:48 (the shortest stop, s 0.501), one option at a
   time, with a time cap. Stops at s 0.39 to 0.5 are early in the run, which points at the start (cone data or the
   starting state at D 34 for these solutions) and not at precision. Check the cone sets of solutions 7 to 11 near D 34
   against the neighbors first.
2. Solution 6 misfit of 1.4e-3 at D >= 31 is the same size as the stops: probably the same cause (the equation left
   out). Fixing one likely fixes both.
3. Only then add rows and rerun `rows`, `table`, `fit`, `fit2`, `test`, `test2`, `dips`, `dips2`, `free`, `parts`,
   `check`, the plot. Fits and bars move with each row; R2 is not blind, so a new test of it needs its constants frozen
   first (d 0.168, k 6.52e-5, q3 2.260, f_lo 23.3, f_hi 54.5, w_c 2.95, w 0.1) and the bars written down.
4. A `--groups=modes` run of `horizon_wave.py` for step 3 was never made.

## Traps

- A replay needs Mb = M. `replay` passes it; `--mb=8` makes invalid rows (the lost hour).
- `replay` takes the fewest-bits row of `cauchy_horizon.csv`; `--hi` takes the most-bits row (640 bits, J 115, Jc 300).
- Angles must be read in the frame where m1 is real; use chi and f = arg(B/A) - chi.
- Do not use `scratch/ab.py` angle columns (wrong frame).
- `wait-arriba log` takes one file. `process-arriba kill` needs the pattern form, not a bare pid.
- 6:28:48 took about 90 min on a machine at load 11; time the hardest case first.
- The planted check's angle tolerance is 3.5 degrees (changed once, see REPORT.md). Do not tighten it to 5%.
- Sync the raw folder with `~/Source/out-echoleft/sync_raw.sh`; if its push is rejected, run `git pull --rebase` in the
  raw clone, then push. Never force-push the raw repo.
- Other jobs (`out-reaction170`, `out-loopchk`) share the machine; leave them alone.
