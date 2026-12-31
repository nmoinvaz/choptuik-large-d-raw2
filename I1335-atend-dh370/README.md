# I1335-atend-dh370: waves of angular number l where the light rings of solution 1 end (D_end = 3.46268)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335. Code and notes: branch
`wip/i1335-atend` of choptuik-large-d (commit 6a556f948 at the time of writing), `solver/newmath/at_ring_end.py` and
`notes/RINGS_MERGE_WAVES.md`.

- `forecast.md`: the forecasts written before each run and their scores. `forecast_table.csv`, `forecast_run.log`,
  `forecast_flip.log`: the output of `at_ring_end.py forecast`.
- `in/walks/`: `rtshoot walk` tables of the backgrounds (D 3.45 down and 3.4575 to 3.475 up). `in/rts/`: the `.rts`
  states. `in/cone/`: the D 3.45 lift state read from raw repo 1 `I1231-macm3/states/`. `in/D3.4685_nq160.npz`: a
  pilot sample.
- `states/`: the 320-node samples of each background, the inputs of every rate run.
- `r1/`: rates (`rates/` one CSV per l, D, N), `rates_table.csv` (the 47-row table), `own.csv` (the solution's own field
  and constant checks), `wave_D*_l*.csv`, `cone/` (the cone_match.py attempt at D 3.45, no rate), job scripts,
  `jobs.log`, logs.
- `r2/`: the collapse (forms A, B, C, with the controls) and onsets outputs on the final rate set. Earlier collapse
  outputs in `r1/` (collapse_*.csv, onsets.csv) are void: they were made before the l = 256 rows at D 3.475.
- `build.log`: the build of rtshoot.
