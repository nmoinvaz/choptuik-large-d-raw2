# I1335-waves2-surface: waves with many lobes on solutions 2 and 3 (#1335)

Machine: surface-laptop-4 (Windows 11). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335
Code: `solver/newmath/waves_higher.py` and `ring_waves.py` on branch `wip/i1335-waves2`.

Not to be pushed: `bg/**/*.npz` (the sampled backgrounds, over 90 MB each; `waves_higher.py sample` rebuilds them from the
states) and `rtshoot-target/` (a build). Both were moved to the sibling folder `out-waves2-big/`, which is not to be pushed.

- `in/`: the input states (solutions 1, 2, 3).
- `s2new/`, `s2D343/`: solution 2 states solved here with `rtshoot` (profile quick) at D 3.43125, 3.78125, 3.85625,
  3.88125, 3.98125, 4.03125, 4.23125.
- `s3polish/`: solution 3 states polished with `rtshoot newton` at D 4.1, 4.16, 4.22, 4.34.
- `bg/`: the sample check logs.
- `r2/`: the road check on solution 1 and its shift and angular-term controls. `c1/`, `c2/`: controls on solutions 2 and 3, and
  the rays-frame control.
- `s2r2` to `s2r9`, `s3r1` to `s3r14`: the runs of `ring_waves.py rates`, one csv and one log each (a run stopped before
  its end has a log only). `runs.txt` lists the csv files `waves_higher_rates.csv` is collected from.
- `d1/` to `d4/`: runs with the damping off (`--diss=0 --nochecks`).
- `pilot/`, `s2x/`, `s2t/`: runs that found the inner edge and the time step solution 2 needs.
- `r1/`, `s2r1/`: void (runs on the first sampler, and with an inner edge inside the ring).
- `forecast.md`: forecasts written before the runs, and their scores.
