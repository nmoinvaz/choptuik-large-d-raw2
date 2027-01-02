# I1331-aim3d4-surface: strength and aim tuned together, starting near solution 3 at D = 4

Machine: surface-laptop-4 (Windows 11), 2027-01-01.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branch `wip/i1331-aim3d4` of choptuik-large-d, `solver/matter/aim_three_d4.py` (docstring: the method),
notes/AIM_THREE_D4.md.

## Layout

| folder or file | what it holds |
| :-- | :-- |
| `refs/` | `refs_w3_J480.npz`, the state and modes of the three solutions that every border starts from; `refs_w3_J480_margin1.4.npz`, the earlier one the first set used; logs of `refs` and of its planted test and mutations |
| `runs/` | the border runs that the repository's CSV files are made from: `border.json`, `lo.npz`, `hi.npz` per run |
| `logs/`, `lists/` | each run's log, and the lists of runs with `border.sh`, the script that starts them |
| `runs_margin1.4/` | the first set, on the earlier state file: not used by any number |
| `runs_stopped/` | runs stopped before a border: progress only |
| `control/` | the border with the horizon test's sign turned |
| `check*.log` | `aim_three_d4.py check` as committed and with each `--mutate=` |
| `probes/` | where the past light cone sits in the frame (`probe_cone.py`) and the continuation of the slice past it (`probe_aaa.py`), with `probes.log` |
| `forecast.md` | forecasts written before the runs, and their scores |
| `note_tables.py`, `show.py`, `rate_rule.py`, `mkcache.py` | the note's tables from the runs CSV, a print of the CSVs per run, the two step rules compared (`rate_rule.log`), the double-double grid cache |

The borders were run on a state file that differs from `refs/refs_w3_J480.npz` only in the stored Δ of solution 3
(`refs/final_cmp.log`), which no border reads.

Names of runs: `s<S>_m<mode><m|p>_J<J>_g<margin>_w<w>` starts on solution S, minus or plus 10⁻³ of a growing mode;
`s3_e0` adds no mode; `k1_*` is the known case on solution 1; `dd_` is double-double. A name without `_w` has w = 3.
`--cut` is 0.55 w.

The two state files differ in the data of the stored slice (1.4 and 2.8 cone radii). Their states agree to 3.4×10⁻⁷ and
their modes to 1.6×10⁻², which moves p* of a start by about 4 %.

## Commands

The inputs are `I1326-flow-low-mm5/sol` of choptuik-large-d-raw and `I1331-aim4-win2/refs/refs_J240.npz` of this
repository. From the code repository's root, with SOL and REFS12 those:

    python3 solver/matter/aim_three_d4.py refs --in=SOL --refs12=REFS12 --out=refs/refs_w3_J480.npz --w=3 --J=480 --Jstate=800 --procs=6

The borders: each line of `lists/*.lst` is a name, the state file and the options of
`aim_three_d4.py border --refs=FILE --name=NAME --out=runs ...`.
