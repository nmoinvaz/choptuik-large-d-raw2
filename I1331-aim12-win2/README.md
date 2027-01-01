# I1331-aim12-win2: strength and aim tuned together, starting near solution 2 at D = 12

Machine: win2 (desktop-pc, Windows 11).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branch `wip/i1331-aim12` of choptuik-large-d, `solver/matter/aim_tune.py` (docstring: the method), notes/AIM_TUNE.md.

## Layout

| folder or file | what it holds |
| :-- | :-- |
| `refs/` | reference states of solutions 1 and 2 on J = 60 and 80 with their half-echo maps |
| `runs2/` | the border runs that the repository's CSV files are made from: `border.json`, `lo.npz`, `hi.npz` per run, and logs |
| `runs/` | void: the same borders with central time in float64 counted from the start, which kept about 6 digits of a short half echo. Same p*; one growth rate was off by 2 % |
| `rerun.py`, `g1_rerun.log` | the script and log that made `runs2/` from `runs/` |
| `s1known/` | the stored tuned run of solution 1, made again (stage 1) |
| `explore/` | float64 and early double-double runs made while the method changed; not used by any number. `d1_void_float64` and `f7_void_nan` are void |
| `check*.log` | `aim_tune.py check` as shipped and with each `--mutate=` |
| `forecast.md` | forecasts written before the runs, and their scores |

Names of runs: `s2_m<mode>_e<eps>` is solution 2 plus eps times its growing mode. `_J80`, `_J100` is the grid (60 if none).
`stay_*` are float64 borders for starts on solution 2 and 1e-5 and 1e-4 from it. `s1_*` start on or next to solution 1 (the known
case), `grid_*` are float64 borders of one of them on J = 100 and 120.
`_T<time>` holds the end time fixed, `_turned` turns the sign of the horizon test (both controls).

## Commands

From `solver/matter/`, with `DIR` the folder `I1331-cutpick-dh370/in/cone` of this repository:

    python3 aim_tune.py refs --in=DIR --out=REFS --J=80
    python3 aim_tune.py border --refs=REFS/refs_J80.npz --J=80 --name=NAME --out=RUNS --mode=2 --eps=1e-3 --dd --mid=P --width=3e-8 --tol=1e-22
    python3 aim_tune.py table --refs=REFS/refs_J80.npz,REFS/refs_J60.npz --dir=runs2 --field=s2_m2_e1e-3_J80

`--mid` is the float64 border, which the same command without `--dd`, `--mid`, `--width` and `--tol` finds.
`--dd` needs multidouble and gmpy2.
