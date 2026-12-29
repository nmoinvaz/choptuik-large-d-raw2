# I1331-nullcone-dh370: runs of the null-cone program near the second echoing solution (D = 12), logs, forecasts and scripts

Machine: dh370-fedora (Linux, x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branch `wip/i1331-nullcone` of choptuik-large-d (`solver/matter/near_null.py`, `solver/matter/null_collapse/`).
Note: `notes/NEAR_SECOND_NULL.md` on that branch.

| folder | holds |
|---|---|
| `scans/` | one jsonl per scan or tune of the scored runs (`s{1,2}{a,b,c}{0,1,2}_N{N}_*.jsonl`: solution, bump, continuation, grid), their logs, the run scripts `plan*.sh`, `rescan.sh` |
| `tunes_r0/` | k-section tunes under the dispersal fraction 0.1 (several found the edge of a lull; kept as run) |
| `tunes_r4/` | the tunes redone at dispersal fraction 0.001 (`NN_DISP=0.001`) |
| `dispcheck/` | reruns at fraction 0.001 of runs dispersed at 0.1 |
| `val/` | validation: D = 4 and D = 12 smooth data (`g2_*`, `g10_*`), free runs of solutions 1 and 2 (`free_*`), constraint residual (`cres*`) |
| `run/` | outputs of the program for the early checks (csv and out files) |
| `inputs/` | the cached cones (`prof_s1.npz`, `prof_s2.npz`) and the base fields of the runs (`base_*.npz`) |
| `forecast.md` | the forecasts and rules, written before the runs and scored after them |

Commands (from the root of the code repository, venv with numpy, scipy, python-flint, mpmath, sympy):

    export PYTHONPATH=$PWD/solver/matter
    python3 solver/matter/near_null.py scan s2:a:1 640 -0.06 0.02 21 $RAW/scans/s2a1_N640_fine.jsonl
    NN_DISP=0.001 python3 solver/matter/near_null.py tune s1:c:1 640 -0.002 -0.0006 1e-9 $RAW/tunes_r4/s1c1_N640.jsonl 3
    python3 solver/matter/near_null.py table solver/matter/data/near_null.csv $RAW/scans/*.jsonl $RAW/tunes_r0/*.jsonl $RAW/tunes_r4/*.jsonl $RAW/dispcheck/*.jsonl
    python3 solver/matter/plot_near_null.py

`stage.sh` copies the working directory into this folder. A record is `{spec, N, p, disp, verdict, u, mbh, zeros, steps,
regrids}`; a record without `disp` was run at 0.1.
