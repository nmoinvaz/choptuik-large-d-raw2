# I1331-cascade_dd-dh610: double-double runs of the flow on solution 2 and solution 1 (D 4), with mode data and outputs

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331. Code: branch `wip/i1331-cascade_dd` of
choptuik-large-d (`solver/newmath/flow_cascade/`, `solver/newmath/cascade_dd.py`). Run on 2027-01-01 UTC, one thread per process.

| folder | holds |
|---|---|
| `st/` | the stored D 4 states the polish started from |
| `pol/` | polished solutions 1 and 2 (`s1.txt`, `s2.txt` with `.fr` frozen step fractions and `.mono`, the half-period matrix) and the logs |
| `modes/`, `r4_s*modes.npz` | eigen-decomposition of the two matrices: multipliers, right and left vectors, `.vec` and `.lvec` files |
| `r1/` | undisturbed solution 1 runs (`u1.rec`, `.dev`, `.states`) |
| `r2/`, `r3/`, `r4/` | first probes, and the logs of the amplitude Newton steps (`s1t`-`s1x`) |
| `r5/` | solution 1 scan `c.out` (x1 = 1e-8 to 1e-24), the solution 2 scans and the bisections at eps 1e-3 (`bs2a`: refine 1; `bs2b`: refine 8), the refine test `f_*`, `g_*` |
| `r6/` | solution 2 with no slow-mode push: scans `h.out`, `i.out`, the amplitude Newton `t4`, the x1 bisection `u1`, the two ends of its last bracket `v_lo`, `v_hi`, the traces `w_*`, the controls `cb_*` (b = 1e-3) and `cs_*` (mutate=sign) |
| `chk/` | the three files `cascade_dd.py check` reads: `s1.rec`, `s2_lo.rec`, `s2_hi.rec` |

`probes.tar.xz` in `r5/` and `r6/` holds the `.rec`, `.dev` and `.states` of the bisection probes. Each run writes `NAME.rec` (clock, rho,
H at the center, min f, core, grid, p0 per step), `NAME.dev` (per piece: clock, piece, max deviation of the profile, of the series, of H(0))
and `NAME.states` (the state at piece 0 of each half period); its last stdout line is `END outcome s clock steps n min_f x refined_pieces n`.

Commands, from the repository's root (`BIN` = `flow_cascade`, built with `cargo build --release` in `solver/newmath/flow_cascade`):

```
BIN polish pol/s2.txt OUT refine=1 ; BIN modes pol/s2.txt pol/s2.mono
python3 solver/newmath/cascade_dd.py modes pol/s2 modes/s2.npz --h=3.848154261257079 --nkeep=4
python3 solver/newmath/cascade_dd.py tune pol/s2.txt r4_s2modes.npz --vec=0,3,1,2 --x=0,0,0,0 --h=3.848154261257079 --theta=1e-8 --thmin=1e-12 --tag=t4
python3 solver/newmath/cascade_dd.py bisect pol/s2.txt r4_s2modes.npz --vec=0,3,1,2 --base=0,B,E1,E2 --lo=-1e-22 --hi=1e-22 --rounds=30 --tag=u1
python3 solver/newmath/cascade_dd.py check chk
```

`r7/`: bisections of x1 on solution 2 with V1 (rate 1.76) seeded at 1e-8, 1e-11 and 1e-14 (`ladder.sh`, logs `L*.log`, brackets `L*.csv`,
probes in `probes.tar.xz`), and the runs of each last bracket's two ends (`end_*`).
