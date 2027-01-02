# I1326-tailfac-win2: held solves of the echo-free ladder at D = infinity and the far part's factor read from them

Machine: desktop-pc (Windows 11, 20 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: `solver/inner_conv/tailfac.py` and `solver/inner_conv/ladder` on branch `wip/i1326-tailfac` of the code repository.

| folder | holds |
| --- | --- |
| `r*/` | one round of runs: kept states `w<omega>_a<alpha^2>_J<J>_M<M>.txt.gz` (the ladder program's text format, gzip), `states_*.csv`, `read_*.csv` (one reading per power) and `log_*.txt` |
| `w<omega>_J<J>/` | states walked up in alpha^2 in small steps (`scripts/walk.py`), same files as a round |
| `readings/` | the reading files the tables are made from |
| `scripts/` | the shell wrappers that started the rounds |
| `forecast.md` | forecasts written before each step, with the scores |

Commands, from `solver/inner_conv` of the code repository (`MD` points at multidouble's Python package):

    python tailfac.py chain OUT W J M A2,... --exe=<ladder> [--a=SCALE] [--from=STATE]
    python tailfac.py table readings/*.csv --md=MD

Void: `r1`, `r2` readings (wrong formula for tau), and the omega 11.4376 states of `r28` (one jump from alpha^2 0.8 to 0.87 landed
on another solution), which are not copied.  `states.csv` lists every kept state with its file.

**Off the family:** the states in `states_off_family.csv` converged to another root (a long step in alpha^2 or omega at
omega 9.996 and above): their |Y_(0,1)/Y_(0,0)| is off the curve of the other omega. Do not use them.
