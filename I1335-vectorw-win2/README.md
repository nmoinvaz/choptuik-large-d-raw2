# I1335-vectorw-win2: waves of vector type (the metric's own) on solution 1, D 3.2 to 5, l 2 to 64

Machine: desktop-pc (Windows 11, x86-64, Python 3.14, numpy 2.5.4, scipy 1.18.1, sympy 1.14.0), at most 5 processes, one thread each.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code and note: `solver/newmath/vector_waves.py`, `plot_vector_waves.py`, `vector_waves*.csv` and `notes/VECTOR_WAVES.md` of choptuik-large-d. The script's docstring gives the commands.

| folder or file | holds |
|---|---|
| `bg/` | the backgrounds sampled for this task (`light_rays.py sample`); the others it used are in I1335-lightring-dh610/bg |
| `scan/` | one CSV per `vector_waves.py rates` run: v vector, t test field, o in Omega; m1, m2 the two harmonic counts; d_, d2_ at dissipation 0.5, 2 |
| `logs/` | the logs of the checks, samples and runs, and `jobs_done.log` (end time, exit code and seconds of each run) |
| `forecast.md` | forecasts and their scores, in the order written |
| `*.sh`, `*.py`, `jobs_*.txt` | how the samples and runs were queued |

Sources of the states: `hp/data/lowD_states` of the code repository, and folders I1231-* (`lift1231_*`) and I361-tensor-sprite (`first_200.npz`) of choptuik-large-d-raw.
