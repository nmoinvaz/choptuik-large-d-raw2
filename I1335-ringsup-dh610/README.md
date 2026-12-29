# I1335-ringsup-dh610: ring scans, most turns, caught rays and polish CSVs for solutions 2 to 6 (light rings)

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335 (its title is about non-spherical
perturbations of solution 1, not light rings). Branch `wip/i1335-ringsup` of choptuik-large-d, note `notes/LIGHT_RAYS_HIGHER.md`.

- `csv/rings/`, `csv/dense/`: `light_rays_higher.py rings` on each sample (26 x 21 starts; dense 104 x 81 for solutions 2 and 3 around the ring end, 52 x 41 for
  solution 4 D 5 and solution 6 D 7.4), with their logs.
- `csv/turns/`: `light_rays_check.py turns` on each sample. `csv/caught/`: `light_rays_check.py caught`. `csv/polish/`,
  `csv/polish_d7_rt.csv`: `light_rays_higher.py polish`. `csv/log_test_rings.csv`: the rings of the S4 D 7 log sample.
- Top-level `*.log`, `*.sh`, `*.txt`: the logs, the run scripts and their lists. `forecast.md`: the forecasts and their scores.
- The samples (`.npz`, 450 MB) are not stored: `light_rays_higher.py sample` (RT states of solutions 2 to 4) and `samplelog` (the log-radius
  states of solution 4 below D 7 and solution 6; `--over=2`, `--Nq=640` below D 6) make them from the states named in the note.
- `paths.log`: `plot_light_rings_higher.py paths` (rays of solutions 1 to 4 at D 5). `chk*_*.log`, `chk*.rings.log`: the `samplelog`
  slope check with `--mutate=over` (no effect) and `--mutate=nq` (exit 1).
- Commands: `light_rays_higher.py sample|samplelog|rings|polish|mergeturns|table`, `light_rays_higher_collapse.py`,
  `plot_light_rings_higher.py paths|plot|--check`, all from `solver/newmath/` of the branch tip named in the note's folder README.
