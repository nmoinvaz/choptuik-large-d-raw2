# I1326-sloperev-mm5: logs and inputs of the independent review of proof/FRONT_SLOPE.md

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-sloperev` of choptuik-large-d, `solver/newmath/review/front_slope/`, commit a7f7a8646. The
review and its table of commands and exit codes are `proof/FRONT_SLOPE_review.md` on that branch.

| path | holds |
|---|---|
| `in/` | copies of the inputs: the states of solutions 1 to 3 (`n1.txt` to `n3.txt`) and the D = infinity center |
| `*.log`, `*.json`, `exits_indep.txt`, `run_n3.sh` | the independent a1, the Lemma 3 norms, the sizes of section 1.4, the symmetry check |
| `cert/` | the reruns of `front_slope_cert.py` and of `cert_scaled.py` |
| `note_cmds/`, `finite/` | the note's own commands rerun |
| `my_derivation.md` | the derivation written before the note was read |
| `forecast.md` | forecasts and scores |

Run from `solver/newmath/review/front_slope/`, with `in/` as the state folder.
