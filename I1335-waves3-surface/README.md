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
