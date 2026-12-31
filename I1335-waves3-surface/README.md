# I1335-waves3-surface: test fields with large angular number on solutions 2 and 3 (#1335)

Machine: surface-laptop-4 (Windows 11). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: `solver/newmath/waves_higher.py` and `ring_waves.py` of choptuik-large-d, branch `wip/i1335-waves3`; the run scripts
are the `*.sh` files here. The sampled backgrounds are not kept (up to over 90 MB each): `waves_higher.py sample` rebuilds
them from the states, here and in `../I1335-waves2-surface/`.

- `logs/`: one log per run (also the sample checks of the two new states), with its command and start and end times.
- `done/`: the queued commands.
- `p1/`: the parts of `ring_waves.py`'s runs (`waves_higher.py part`): rates, modes and subspaces.
- `rw/`: `ring_waves.py rates` on finer grids, some with `--diss=100`.
- `join/`: the rows of `ring_waves.py rates` made from the parts (`waves_higher.py join`).
- `s1/`: the second program: spectra, the basis test and the residual test.
- `s2/`, `s3/`: the states solved here with `rtshoot` (solution 2 at D 3.80625, solution 3 at D 4.05).
- `forecast.md`: forecasts written before the runs, and their scores.
- `res2/`: the residual test on solution 2 at l = 8 and its two mutations, run again.
- `sens/`, `sens.py`: a first reading of the damping 100 rate at l = 64, later done by `waves_higher.py ends --swap`.
- `skipped/`: queued commands that were not run.
- `join.sh`, `tables.sh`: the rows from the parts, and the tracked tables from the runs.

## The `agree` runs

Each is `waves_higher.py agree --spectra=A,B,C --rings=R,... --out=s1/FILE`, with R from `rw/`. A, B and C are files of `s1/`
at (degree N1, steps), (N2, steps) and (N1, twice the steps).

| file of `s1/` | A, B, C |
|---|---|
| `agree_r2_D41_l16.csv` | `spectrum_nt3200`, `11_...N256_nt3200`, `10_...N192_nt6400`; then `00la_...N160_nt3200`, `spectrum_nt3200`, `00la_...N160_nt6400` |
| `agree_r2_D416_l16.csv` | `24_...N160_k6`, `20_...N192_nt3200`, `20_...N160_nt6400` |
| `agree_r2_D4_l32.csv` | `14_...N320_nt6400`, `19_...N384_nt6400`, `17_...N320_nt12800` |
| `agree_r2_D405_l32.csv` | `11_...N320_nt6400`, `18_...N384_nt6400`, `16_...N320_nt12800` (does not pass) |
| `agree_r2_speed.csv` | the three `35_speed_*` runs, the x derivative scaled by 1.02 (does not pass) |

`s1/agree.csv` is an earlier run of the first comparison, without the damping column.
