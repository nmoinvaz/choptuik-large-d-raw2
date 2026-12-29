# I1335-pulse-dh370: when in the half echo a wave on solution 1 gains and loses (per-moment energy balance)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: branch `wip/i1335-pulse` of choptuik-large-d, `solver/newmath/ring_waves_cause.py energy ... --series=` and
`ring_waves_pulse.py`. Note: `notes/RING_WAVES_CAUSE.md` section 10.

## Rounds

| folder | what it holds | status |
|---|---|---|
| `res`, `logs`, `jobs` (first round) | two energy runs of D 3.5 (l 4, l 8) made before the series had the weights 1 and x^-n | **void**, kept as it is |
| `r2/` | 18 energy runs with the series of the four weights, without the inner-edge term | **void** (weights 1 and x^-n missed 2 Re lambda by 1.4e-3 at l 2) |
| `r3/` | the same 18 runs with the inner-edge term for the weights 1 and x^-n only | **void** (D 3.45 l 2, weight x^0, pointwise miss 1.3e-2 against the bar 1e-2: x^0 has the edge term too) |
| `r4/` | the same 18 runs with the inner-edge term for every weight | the round the tables and the picture are made from |

Each round has `jobs/energy.txt` (one command per run), `logs/energy_<D>_<l>.log` and `res/energy_<D>_<l>.csv`,
`res/series_<D>_<l>.csv`.

`forecast.md` holds the forecasts, written before the runs, with their scores. Every file other than `forecast.md`, `REPORT.md` and
this README is a run's output.
