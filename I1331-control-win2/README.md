# I1331-control-win2: collapse runs started from solution 1's stored state at D 20.043653 (#1331, step 2)

Machine: win2 (desktop-pc). 2026-12-26, from 10:22 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Made by `solver/matter/near_start.py` with `solver/matter/ell_collapse_dd.py` (branch `wip/i1331-control`):
`init*_N.npz` the initial data on N cells across the first slice, and one `.npz` and `.log` per run, `<kind>_N`. The
table made from them is `solver/matter/data/near_start_control.csv` of the code repository.

## Commands

`near_start.py` stands for `python solver/matter/near_start.py`, run from the code repository's root, with `R` this
folder. The state is `I254-mac/states/up2_D20.0437_M48.npz` of the first raw repository.

    near_start.py data --state=up2_D20.0437_M48.npz --cells=N --out=R/init_N.npz          # needs hpkernel
    near_start.py data ... --out=R/initdelta_N.npz --mutate=delta
    near_start.py evolve --init=R/init_N.npz --out=R/in_N.npz
    near_start.py evolve --init=R/init_N.npz --out=R/long_N.npz --ray-k=30 --kend=25
    near_start.py shape --coarse=R/in_4096.npz --fine=R/in_8192.npz --out=R/shape_4096.npz
    near_start.py table --dir=R
    near_start.py check [--part=power|pure|matrix]

## The growing mode over half a period

`initpw_N.npz` is `data ... --cut=1.2,1.4` (N = 2048, 4096, 8192). `E` is `--ray-k=30 --x0=1.15 --kend=8 --threads=1`.

    near_start.py evolve --init=R/initpw_N.npz --out=R/ctrlpw_N.npz E
    near_start.py evolve --init=R/initpw_N.npz --out=R/runpw_<chain><n>_N.npz --replay=R/ctrlpw_N.npz E --bump=1e-6 --shape=PREV
    near_start.py next --control=R/ctrlpw_N.npz --run=R/runpw_<chain><n>_N.npz --prev=PREV --out=R/pass_<chain><n>_N.npz

| chain | N | first PREV | differs by |
|---|---|---|---|
| A | 4096 | shape_4096.npz | (8 passes) |
| B | 4096 | bump (no `--shape`, `--prev=bump`) | (10 passes) |
| C | 4096 | shape_4096.npz | `--bump=1e-7` |
| D | 8192 | shape_4096.npz | (8 passes) |
| N | 4096 | bump | `next --mutate=noproj` |

`pass_T1_4096.npz` is `next --mutate=noturn` on A's last run.

The pass map as a matrix: `near_start.py basis --dir=R` writes `basis_<q|r><k>.npz`; `runbas_<q|r><k>_N.npz` is the
`runpw` command above with `--shape=R/basis_<q|r><k>.npz` (k = 0..10 on 2048 and 8192, 0..12 on 4096).
`near_start.py eig --dir=R --cells=4096 --degree=D` writes `eig_D_4096.npz` (D = 6, 8, 10; the files here were made by
an earlier form of the same sum, which differs from the script's by 6e-9 relative); `runeig_D_4096.npz` and
`eignext_D_4096.npz` are one more pass of it.

`lpow7_N`, `lpow8_N`: `evolve --init=R/init_N.npz --ray-k=30 --kend=25 --replay=R/long_N.npz --shape=R/eig_8_4096.npz`
with `--bump=1e-7`, `1e-8`. On 4096 cells they end at status 3 (out of cells), as `long_4096` does.

Other kinds are `evolve --init=R/init_N.npz --out=R/<kind>_N.npz` with:

| kind | options |
|---|---|
| in17, cubic, slow | `--ray-k=17`; `--ghost-order=3`; `--speed=0.98` |
| indelta | `--init=R/initdelta_N.npz` |
| self, scale | `--replay=R/in_N.npz`; the same with `--mutate=scale` |
| bump6, bump7, neg6 | `--replay=R/in_N.npz --bump=E`, E = 1e-6, 1e-7, -1e-6 |
| f64bump6, f64bump7 | the same with `--bump-bits=53` |
| mode6, mode7, modeneg6 | the same with `--shape=R/shape_4096.npz` |
| lbump6, lmode6, lmode7 | the same as bump6 and mode6, with `--ray-k=30 --kend=25 --replay=R/long_N.npz` |

## Other files

They record what did not work, made by earlier versions of the script, oldest first:

- `full`, `full2`: the whole grid, two cuts. `base`, `cut2`, `outer`, `ex`: the end on the ingoing ray from x = 1.02.
  `wide`, `wide2`: the ray from x = 1.3.
- `null`, `nulldelta`: the ray that ends on the centre at tau0 + 9/8 Delta. `nulldelta` and `initnulldelta` use data
  that restart at the stored nodes and jump there.
- `diagmargin`, `diagnoghost`: two tries at the ray's end.
- `free6`, `free7`: the bump added in float64, each run moving its own end. `scaleown`: the scaled start with its own
  steps. `tiny`: smaller bumps. `init2`: the initial data as first rewritten with the centre's values.
- `winmode6`, `winmode7`, `winmodeneg6`, `shapewin_4096.npz`: a first mode shape of degree 16, faded out inside x = 1.
  The fade sent a pulse to the centre and the runs failed.
- `sharp-*`: the first power iteration, with the shape faded out over x = 1.02 to 1.05. The fit chased the fade to
  degree 36 and the passes diverged. `testcut_*`: the one pass that showed the fade caused it.
- `ray.json`: the output of `near_start.py ray`.
