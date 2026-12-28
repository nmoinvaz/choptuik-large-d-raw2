# I1326-finite-modes: spectra of the growing spherical modes of echoing solutions 2 to 5 at finite D (logs, JSON lists, forecasts)

Machine: Fly sprite (x86-64 Linux, 8 cores), numpy/scipy float64, 2026-12-28.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `sol2/`, `sol3/`, `sol4/`, `sol5/`: one JSON per run of `solver/inner_conv/mode_finite.py spectrum`
  (name `sN_D<D>_<block>_M<M>_J<J>_s<s>.json`; block A, B, C as in the note; `_<mutation>` marks a control).
  A JSON holds the eigenvalue list with Re > -0.1 and |Im| <= 1.05 omega, the known-mode errors, the windings and the timings.
- `logs/`: the screen output of each run, `batch*.log`: the batch drivers' output.
- `forecast.md`: the forecasts written before the long runs, and their scores.
- Regenerate the tables: `python3 solver/inner_conv/mode_finite.py table <this folder> --csv=solver/inner_conv/data/mode_finite.csv --counts=solver/inner_conv/data/mode_finite_counts.csv`
