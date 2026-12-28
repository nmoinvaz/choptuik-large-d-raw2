# Task D: fixed point in Rust (#1336)

Branch wip/i1336-rust at 0ff1a392f, on origin/main, pushed. Not merged.

## Done
- `ladder/src/fixed.rs`: `Fixed<F, I>`, two's complement, with the C++'s column sum. It names nothing of the solver.
- `Num` takes a whole sum. dd and od keep their bits.
- Fixed point is the default: 4+2 words, then 4+3, then 6+4, and the program says which it took.
- Removed: `ladder_core.h`, `ladder_dd.h`, `ladder_f64.h`, `ladder_newton.cpp`, `ladder_newton_n.cpp`, `mode_hlu_dd.cpp`.
  645e0ec79 has them. The three `capd_*.cpp` files stay.

## One departure
`ladder_climb.py` and `ladder_law_tail.py` stay in octo-double. notes/LADDER_LAW.md says the C++ needed 5 fraction words
for solutions from 68 on and 6 from 91 on. `Fixed` has 4, and takes 6 only when the integer words overflow (4+2, 4+3,
6+4). Not tested at those solutions. LADDER_NUM still overrides.

## Checks before removing
| check | exit | control | control exit |
|---|---|---|---|
| C++ against fixed at D = 16, inf, 24 (M up to 57), same bytes (`fx.py`) | 0 | a start off by 1e-30 | 1 |
| held and noisy solves, C++ against the default, same bytes (`hold.py`) | 0 | noise 1.01 times | 1 |
| five starts past the integer words, od as reference, C++ alongside (`overflow.py --cpp`) | 0 | `--mutate` | 1 |
| `check_ladder_dd.py --num=fixed`, od as reference: 3.5e-68, limit 1e-12 | 0 | product, elimination, equation | 1, 1, 1 |
| dot test (`cargo test --release --lib`, against Big<15>) | 0 | feature `mutate_column` | 101 |
| dd and od against the build before, 9 runs, same bytes (`bits.py`, before the rebase) | 0 | `--mutate` | 1 |

- `check_ladder_dd.py`'s `sum` and `nan` mutations exit 0 with `--num=fixed`: they reach only dd.
- The dot test sums in Big<15>, not Big<8>: Big<8> cannot hold the products exactly.
- After the change of default, `ladder_n.py solve` of solution 3 at D 16 writes the same file in fixed and od. Its
  `residual` reads 1.1e-07 on both, over its 1e-10, so that is the start state's size, not the arithmetic.
- Lints on 0ff1a392f: wrap_prose, proof_status_lint, check_links, make_doc_index check, check_csv_makers,
  check_la_sites, cargo test, cargo build: all 0.

## Times
One Newton step at D = inf (M 49 J 210), empty M5 Pro, 4 threads, medians of 3 alternating runs (`acc_fx.log`).

| | wall | CPU | peak memory |
|---|---|---|---|
| C++ | 4.58 s | 16.39 s | 206.6 MB |
| fixed | 5.02 s (+9.6%) | 17.56 s (+7.1%) | 217.0 MB |
| Big<5> | 7.95 s (+73.6%) | 28.50 s (+73.9%) | 255.6 MB |

Big<5> was +46.8% when measured beside other jobs.

In the D = 24 equality check (M 57, 2 threads, one run each, busy machine) C++ took 231 s and fixed 283 s (+22.8%). That is
not a timing, but a larger state may be further from the C++ than D = inf is.

## Profile, not fixed
One thread, empty machine: fixed +7.4% time, +1.6% instructions, +7.5% cycles. One sample each (`fx/split.py`):

| part | C++ samples | fixed samples | change |
|---|---|---|---|
| Cauchy sums | 4418 | 5049 | +14.3% |
| transforms and linear | 3190 | 3530 | +10.7% |
| elimination | 4607 | 4751 | +3.1% |

A likely cause, not tested: the 8-lane blocks put one point's series 384 bytes apart, against 48 in the C++. Changing
that changes the layout through `kern.rs`, so I left it.

## Large M, od against Big<5> (task C)
| state | od | Big<5> | coefficients differ |
|---|---|---|---|
| solution 11, D = inf, M 57 | 71 s | 26 s | 1.0e-96 |
| solution 9, D 56, M 57 | 146 s | 51 s | 0.0 |

## The table
| solve | C++ | Rust | change | agreement |
|---|---|---|---|---|
| D = inf, fixed | 4.58 s | 5.02 s | +9.6% | same bytes |
| D = inf, Big<5> | 4.58 s | 7.95 s | +73.6% | omega to 7.6e-74, coefficients to 4.0e-69 |
