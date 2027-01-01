# I1326-msup-mm5: outputs on the old and new pins of the move to multishoot 16.0.0

Machine: mm5 (Mac mini M5 Pro, macOS, NEON).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Old pins are commit 25eb7f113. New pins are branch `wip/i1326-msup`. Each pair was run with the scripts in
[scripts/](scripts/), which take the tree, the venv and the output folder as arguments or name them at the top.

| folder | what ran | script |
|---|---|---|
| `hp_old/`, `hp_new/` | the seven `highm_check.py` runs of `hp_bits.yml`, with their controls | `run_hp_checks.sh` |
| `test_old/`, `test_new/` | `cargo test --locked --profile dev-o1` of hp | `run_hp_test.sh` |
| `mc_old/`, `mc_new/` | `modecount_check.py` on two states, and `--mutate=dmat` | `run_modecount.sh` |
| `rt_build_old/`, `rt_build_new/` | rtshoot release build and `cargo test --features few-sizes` | `build_rt.sh` |
| `rt_old/`, `rt_new/`, `rt_ctl/` | rtshoot cases, and `modes --mutate=coef` | `run_rt_cases.sh` |
| `sm_old/`, `sm_new/` | sigmams known cases and mutations | `run_sm_cases.sh` |

The old pin's `sm_old/` stops early where the new pin's results were already checked against the stored values.

bisect/ holds the quad-double residual of sigma_ms at the old and new eta 7 states, built on several multishoot releases
(scripts/bis.sh, scripts/bis2.sh, scripts/qd_cross.py).
