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

sm_old/ stops in mode_rate_centre; sm_old_eta/ holds the old pin's eta 7 and eta infinity runs.

bisect/ holds the quad-double residual of sigma_ms at the old and new eta 7 states, built on several multishoot releases
(scripts/bis.sh, scripts/bis2.sh, scripts/qd_cross.py).

## division/

Which quad-double division is right: sigma_ms's residual at the two eta 7 states on multidouble 8.2.0 and 9.0.0.
The answer is in [division/REPORT_division.md](division/REPORT_division.md). The scripts name their paths under
`/Users/nathan/Source/out-msup`.

| files | what |
|---|---|
| `patch_trace.py`, `build_trace.sh`, `trace_*.txt`, `cmp_trace.py`, `chain.py`, `cmp_F.py`, `dump_F.py`, `step1.out` | first values that differ |
| `judge.py`, `operands.json` | exact relative errors on those operands |
| `optest/`, `check_ops.py` | the operators alone, three versions |
| `centre_mp.py` | the centre series in mpmath |
| `make_var.sh`, `build_var.sh`, `run_step5.sh`, `step5/`, `step5_table.py`, `cross.out` | one division put back at a time |

## planted/

`planted_records.jsonl`: sigma_ms's planted-truth records on the new pins, M = 8 with its four mutations (copied from
`sm_new/planted*.json`) and M = 16. `matter/sigma_ms/tables.py --planted` reads it.
