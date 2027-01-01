# I1335-fluidrings-dh170: run logs and tables of the light-ring search in the radiation-fluid critical solution

Machine: dh170-fedora (x86-64 Linux, float64 solver, one thread per job, nice 10).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: branch `wip/i1335-fluidring` of choptuik-large-d, `solver/newmath/fluid_rings.py`; the note is `notes/FLUID_RINGS.md`.
Run times 2027-01-01 00:13 to about 04:00 UTC.

Result: V = -xi^2/r^2 has no level point at any of 89 values of k from 0.01 to 0.88, so there is no light ring.

## Folders

| folder | what it holds |
|---|---|
| `r1` | arb solver output at k = 1/3 (`arb_k13.json`) and the first scan log |
| `r8` | the final chain from k = 1/3 up to 0.88 (55 rows, 01:31 to 02:06 UTC); its down chain was stopped (`VOID_down.txt`) |
| `r15` | the final chain from k = 1/3 down to 0.01 (33 rows; rows k 0.02 to 0.33 came from an earlier run, k = 0.01 is new) |
| `r16` | the scan of 89 k in three parts, the merge and the curves of the graph |
| `r17` | controls, profile, rays and every `--mutate=` run on the final code, each log ending `exit N`; plot `--check` and `--mutate=drop` |
| `r18` | arb cross-checks of the small-k centre at k = 0.2 and 0.1, a rerun at k = 1/3, and the failed k = 0.02 attempt |
| `fluid_rings_scan.csv` | the merged scan, the same as in the code repository |
| `forecast.md` | forecasts written before the runs, and their scores |

Earlier rounds of runs (folders r2 to r7, r9 to r14 of the working directory) used code that was later changed, and are not
kept.

## Commands

From `solver/newmath` of the code checkout at `wip/i1335-fluidring`:

    fluid_rings.py solve --arb=r1/arb_k13.json
    fluid_rings.py profile
    fluid_rings.py controls
    fluid_rings.py rays
    fluid_rings.py track --dir=up        # r8
    fluid_rings.py track --dir=down      # r15
    fluid_rings.py scan --part=0/3 --outdir=r16    # parts 0, 1, 2
    fluid_rings.py merge --indir=r16
    fluid_rings.py curves
    plot_fluid_rings.py --check

The arb runs are `solver/matter/fluid_css_solve.py` (r1, r18).
