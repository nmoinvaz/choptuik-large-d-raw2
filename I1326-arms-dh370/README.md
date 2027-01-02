# I1326-arms-dh370: tangent runs of the recursion at solutions 8 to 100 (D = infinity), the tail factor tau and the source K read apart

Machine: dh370-fedora (Fedora, 12 cores, one thread per job). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-arms` at ce9d9460b (REPORT_arms.md, `solver/inner_conv/arms_apart.py`, `plot_arms_apart.py`, notes/ARMS_APART.md). The
tangent run is `ladder` (solver/inner_conv/ladder, release build) with `LADDER_TANGENT=1 LADDER_ROWS=60` and `LADDER_WORDS=F,I`
from `scripts/run_tan4.sh STATE LOGPREFIX F,I`; it writes `LOGPREFIX_tangent.log` and `LOGPREFIX_time.log` (`time -v`).

Folders (one per round of runs; r1 and r6 are void):

- `r2` solutions 8, 12, 16, 20 first readings; `r3` solution 8 at J 120 to 300 and solution 28; `r4` solutions 36, 50, 75, 100;
  `r5` solution 16 at J 215 and 290 and the M 9 and M 13 checks; `r7` second readings at 36, 75, 100; `r8` at 45 and 50, and
  `redo_omega.sh`; `r9` solution 60 and second readings at 12, 20, 28, 60; `r10` the final passes of the terms in omega
  (`redo_final.sh`, `pass1.log`, `pass2.log`, `zero_pass1.csv`).
- `sq*` the mode factor A of each reading (`sqrtlaw.py mode` of branch `wip/i1326-sqrtlaw`, run by `scripts/addmode.sh N STATE`).
- `forecast.md` the forecasts written before each run longer than 10 minutes, with their scores.
- `apart_before_omega.csv`, `zero_before_omega.csv` the tables before the terms in omega (the slope-term readings).

The input states (724 MB, solutions 8 to 100 at several M and J) are not copied; they are the states of the ladder folders of the
raw repositories. Commands from the worktree, in solver/inner_conv, with `P=venv python`:

    $P arms_apart.py N STATE --log=LOG --wterms=ladder_arms_zero.csv --write
    WT=--wterms=ladder_arms_zero.csv r10/redo_final.sh PASS
    $P arms_apart.py again N        # two readings agree: exit 0
    $P plot_arms_apart.py --check   # exit 0
