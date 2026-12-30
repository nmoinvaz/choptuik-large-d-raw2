# I1329-seriesconv-dh610: logs of the series convergence programs at finite D

Machine: dh610 (20 threads, python-flint)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1329

- `all_r*.log`, `check_*.log`, `mut_*.log`: runs of `proof/check_series_convergence.py` and its controls.
- `lake_build.log`, `ci_review.log`: the Lean build and review files of `lean/DSS/ModeShiftConvMaj.lean`.
- `forecast.md`: what was expected before the runs.
- `review/`: reruns with 5, 7 and 10 workers after the precision of e was fixed (`rc.txt`: exit codes).
