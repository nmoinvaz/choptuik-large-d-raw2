# I1331-modesD4-dh170: growing modes of solutions 2 and 3 at D 4, logs, scripts, states, zeros

Machine: dh170-fedora. 2026-12-26 from 20:24 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

- `forecast.md`, written before the runs (in `scripts/`).
- `states/`: solution 2 at D 4.13125 (M 32, 48), solution 3 at D 4 (M 64, 128 made from the given M 96 by newton).
- `logs/`: the box, the ellipses, the refinements and `kinds` of each run. `scripts/`: the commands that made them.
- `zeros/`: Beyn vectors (`v_*`) and refined vectors (`r_*`). The Beyn contour files (24-55 MB) are not kept.
- `REPORT.md`: verdict, commands with exit codes, discrepancies. Branch `wip/i1331-modes-d4` holds the table rows (`rt_modes_final.csv` is its copy).
- `rt_modes_dropped_control.csv`: the final CSV with one zero of the closed M 32 box left out; `check --csv=` on it must fail (exit 1).
