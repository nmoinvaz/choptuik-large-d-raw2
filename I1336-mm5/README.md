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

multidouble 10.8.0 and `LADDER_NUM=big` (Big<5>), branch wip/i1336-rust at a8b819c1c:

- `checks108.sh`, `checks108.log`, `checks108/`: the ladder checks on 10.8.0, and `check_ladder_dd.py --num=big` with its
  controls (`checks108/big*.log`).
- `la_dd_bits*.txt`, `mode_hlu_108*.log`: `la_dd_bits.py` on 10.6.0, 10.7.0 and 10.8.0, and `mode_hlu.py check` on 10.8.0.
- `acc_big.sh`, `acc_big/`, `acc_big_summary.md`: solution 6 at D = infinity in C++, octo-double and Big<5>.
- `prof/big.*`, `prof/cpp.*`, `prof_summary.py`, `prof_summary.md`: samples of the Big<5> and C++ solves.

Large M, octo-double against Big<5> (task C):

- `largeM.py`, `largeM*.log`, `largeM/`: solutions 9 and 11 at M 57, and the control.

Fixed point in Rust (task D), branch wip/i1336-rust at 0ff1a392f:

- `report_d.md`: the verdict, checks and tables.
- `acc_fx.sh`, `acc_fx.log`, `acc_fx/`: solution 6 at D = infinity in C++, fixed point and Big<5> on an empty machine.
- `fx.py`, `fx/`: fixed point against the C++, byte for byte; `fx/*.sample*` and `fx/split.py` profile one thread.
- `hold.py`, `hold/`: the held and noisy solves against the C++.
- `overflow.py`, `overflow/`: starts that pass the integer words.
- `bits.py`, `bits/`: dd and octo-double against the build before.
- `final_checks.sh`, `final_checks.log`, `final/`: all of the above again, the dot test and the lints, on the last build.
- `checks_fixed.sh`, `checks_fixed/`, `final/checks_fixed.run.log`: `check_ladder_dd.py --num=fixed` and its controls.
