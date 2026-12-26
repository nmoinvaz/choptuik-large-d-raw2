# I89-lemmas-review-sprite: independent review of Lemmas G and D of the weighted norm (#89)

Machine: choptuik-sprite1 (Fly, x86-64 Linux, 8 cores), 2026-12-26, 18:01 to 19:08 UTC; `rerun/` on choptuik-sprite4, 19:31 to 19:42 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Logs of `solver/inner_conv/far_weighted_review.py`; the review is `proof/A_far_weighted_lemmas_review.md` of the code repository.

- `FIRST.md`: the first verdict. `forecast.md`: what was expected before the runs.
- `final_check.log`: `check --state=S` without a mutation. `mut/`: one log per planted fault.
- `price*.log`, `rows.log`, `sect.log`, `lemma9*.log`: the commands of the same names.
- `rerun/`: the same check, its eight planted faults and `K`, `price`, `far`, `rows`, `dsum` run again on another machine and another state of the same D
  (`u_13_90_100.npz`). Exit 0 without a fault, 1 with each.

The state S is `conv.py`'s, D 100, M 13, J 90: `conv.py zero first 40 0.06 5,9 --out=z0.npz`, then
`conv.py go z0.npz 9:60:0.05:inf,13:90:0.05:inf,13:90:0.05:200,13:90:0.05:100 --name=first --out=u`.
