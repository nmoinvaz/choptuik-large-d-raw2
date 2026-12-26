# I1326-endless-review-sprite: independent review of proof/LADDER_ENDLESS.md, outputs of its program

Machine: choptuik-sprite4 (8 vCPUs, x86-64 Linux), python-flint 0.9.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `second/`: the logs and tables of `solver/inner_conv/ladder_endless_review.py`, both parts of the review (part 2 is
  about dcc8d20fc). `mut_*` and `*_mut*` are the controls, which exit 1. REPORT.md has the commands and exit codes.
- Three of the count logs disagree with the zeros, for known reasons. `count43.log` (winding 3, one zero) used an early
  tracer that could lose a whole turn, `count_coarse.log` is the control that brings that fault back, and
  `count_ladder.log` ran with `--ladder-only`, without tracing. `count.log` is the final run: winding 5, five zeros.
- `first_changed/`: the three files of part 1 that part 2 wrote again.
- `rerun/`: a rerun of both programs' checks and controls from commit 090742cab; `rerun.txt` has the exit codes.
