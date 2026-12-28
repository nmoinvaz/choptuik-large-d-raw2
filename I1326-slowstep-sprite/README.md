# I1326-slowstep-sprite: the step between echoing solutions at a fixed D, and the core of the plateau

Machine: a Fly sprite (x86-64 Linux); `rerun/` on dh370-fedora (x86-64 Linux).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: what was expected, written before the runs.
- `final_*.log`: `solver/cauchy/drift_core.py measure`, `orbit --level=0.2` and `rates` as they stand in main. `measure.csv`,
  `orbit_0.2*.csv` and `rates.csv` are their tables.
- `orbit.log`, `orbit.csv`: the first run of `orbit`, at level 0.1.
- `rerun/`: `step_fixed_D.py` (`table`, `ratios`, `planted` with two controls) and `drift_core.py` (`orbit`, `measure`, `selftest` with
  three controls). `rc.txt` lists the exit codes, 1 for each control. The tables equal the committed ones byte for byte.
