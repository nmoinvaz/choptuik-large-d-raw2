# I1336-mm5: the Rust series solver and LU against the C++ ones

Machine: macmini-m5-pro, 4 threads, nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1336.
Code: branch wip/i1336-rust; multidouble branch feat/hessenberg-clu at fabe1b3. REPORT.md has the verdict and tables.

The scripts name this machine's paths, as run. The C++ builds are of commit 645e0ec79.

- `states/`: the input states of the solves, from the folders `notes/LOW_D_MATH.md` names.
- `bench/`: the Cauchy-sum kernel, C++ (`conv_bench.cpp`) against Rust (`cargo run --release --example conv_bench`).
- `checks.sh`, `checks.log`, `checks/`: `check_ladder_dd.py` and `check_ladder_f64.py` with their controls.
- `acc_all.sh`, `acc_all.log`, `acc_summary.md`, `acc/`: time and peak memory of four solves, three runs a build.
- `cmp/`: a first comparison of the outputs on a small state.
- `prof/`: samples of both programs on solution 6 at D = infinity.
- `lu/walks.sh`, `lu/res/`, `lu/logs/`: `mode_walk_dd.py`; `lu/cmp_all.sh` compares them with raw I361-361s4modes
  (the first raw-data repository) and with the C++ kernel.
- `lu/refine.sh`, `lu/cmp_refine.log`: `mode_second.py --factor=dd` through both kernels.
- `lu/check*.log`: `mode_hlu.py check` and its controls.
- `lints/`: the repository's checks on the branch.
