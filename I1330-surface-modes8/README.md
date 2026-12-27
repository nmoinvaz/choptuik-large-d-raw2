# I1330-surface-modes8: the growing modes of echoing solutions 8 to 10 counted again by a second program

Machine: surface-laptop-4 (Windows, 8 threads), Python 3.14, numpy 2.5.4, scipy 1.18.1, 4 threads of OpenBLAS

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1330

Program: `solver/inner_conv/mode_shift_review2.py rates` of the code repository at 619be55ec, float64, `--b=1` (the states' own
radial variable), two sizes for each solution, 27 December 2026 (UTC). The states are those of `I1330-mm5` in choptuik-large-d-raw.

- `r<solution>_<J>_<M>.log`: each run's output, compared with `mode_field.csv`; `rc.txt`: exit codes and times
- `o<solution>/rates_J<J>_M<M>_b1.0.json`: every eigenvalue with Re lambda > -2.2 in |Im lambda| <= 1.08 omega
- `ctl_q_8_100_35.log`: the control with the equation for Q without its +1; it must exit 1
- `run.sh`: the script

`mode_shift_review2.py recount I1330-surface-modes8` makes `solver/inner_conv/data/mode_shift_recount.csv` from the lists.
