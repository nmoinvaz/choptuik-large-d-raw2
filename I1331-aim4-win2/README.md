# I1331-aim4-win2: strength tuned and end point refitted, starting near solution 2 at D = 4

Machine: win2 (desktop-pc, Windows 11).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branches `wip/i1331-aim4` and, for the J = 320 runs after it, `wip/i1331-aim4b` of choptuik-large-d, `solver/matter/aim_tune_d4.py` (docstring: the method),
notes/AIM_TUNE_D4.md.

## Layout

| folder or file | what it holds |
| :-- | :-- |
| `refs/` | reference states on J = 240 (used) and J = 160 (second grid of the refs table) |
| `runs/` | the double-double border runs that the repository's CSV files are made from: `border.json`, `lo.npz`, `hi.npz` per run, and logs |
| `float/` | the float64 borders the double-double runs start from |
| `plus/` | borders and outcome-against-p tables with ε > 0, and the bisections that found the false split |
| `d12/` | the D = 12 borders with ε < 0 |
| `mode3/` | float64 bisections of the mode 3, ε = +10⁻⁴ split: horizon threshold (`bh`), data margin (`m`), cut width (`k`), and the two sides compared |
| `solution3/` | starts on solution 3, not solved |
| `void/` | rounds that failed for a fault of the method or were replaced, each described in `forecast.md`; not used by any number |
| `scripts/` | the shell and Python scripts of the runs and side checks; paths in them are those of the machine |
| `check*.log`, `c10_*.log` | `aim_tune_d4.py check` as committed and with each `--mutate=`; `c10_*` are on the final tables |
| `forecast.md` | forecasts written before the runs, and their scores |

Names of runs: `n_m<mode>_e<eps>` is solution 2 minus eps times its growing mode, `p_*` plus,
`n_e0` with no mode, `s1_*` a start on or next to solution 1
(the known case), `_J160`, `_J240` the grid.  `_T<name>` holds the end time fixed, `_turned` turns the sign of the
horizon test (both controls).  `_wide` is data to 1.75 light cones with `--cut=1.1`, the setting of the `p_*` runs and of
`n_e0_J320`.

## Commands

From `solver/matter/`, with `SOL` the folder `I1326-flow-low-mm5/sol` of this repository:

    python3 aim_tune_d4.py refs --in=SOL --out=REFS --J=240
    python3 aim_tune_d4.py border --refs=REFS/refs_J240.npz --J=160 --name=NAME --out=RUNS --sol=2 --mode=2 --eps=-1e-3 --dd --mid=P --width=1e-13 --tol=1e-28
    python3 aim_tune_d4.py table --dir=runs --refs=refs/refs_J240.npz,refs/refs_J160.npz --field=n_m2e3_J160

`p_m3_J320` is on cuts four times as wide (`--J=320 --mode=3 --eps=1e-4 --margin=1.75 --cut=2.2`).  Its first 20 bisection
steps are in `runs/r6_p_m3_J320.log` (`scripts/dd320.sh`); a low-memory stop of the machine ended that process, and
`scripts/msect.py` went on from its last bracket.  msect.py runs three bisection levels side by side along the serial
path: `scripts/msect_test/compare.txt` shows it bit-identical to `border` on two cases, and different with its control
`--mutate=swap`.  Its runs have the key `resumed` in `border.json`, and their bracket rows start where it did.

`n_e0_J320` is `--J=320 --mode=1 --eps=0 --margin=1.75 --cut=1.1`.  The serial bisection
(`runs/r6_n_e0_J320.log`) was too slow and went on side by side in three steps from the bracket reached: `runs/r7_*`
(msect.sh), `runs/r8_*` (msect8.sh, a deadline that a file moves) and `runs/r9_*` (msect9.sh, tolerance 1e-31), with
the brackets in `scripts/r*_starts.txt`.  Its `border.json` lists the steps of the last part only.

`p_*` runs add `--margin=1.75 --cut=1.1`.  `--mid` is the float64 border, which the same command without `--dd`, `--mid=0 --width=1e-6` and `--tol` finds.
`--dd` needs multidouble and gmpy2.
