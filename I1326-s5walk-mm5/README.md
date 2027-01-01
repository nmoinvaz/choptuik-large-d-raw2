# I1326-s5walk-mm5: solution 5 walked from D 6 toward D 4 in Reiterer and Trubowitz's form

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: forecasts and their scores.
- `probe/`: the scripts of the forecasts and of the start predictions, with their output.
- `exact/`, `fast/`: states (`.rts`) and logs of the two settings; `point.sh` is the command of each point
  (`point.sh DIR NAME START exact|fast THREADS`), with the program `rtshoot` of the code repository (the build
  `rtl10` of the low5 task, sizes 128, 192 and 256 compiled).
- `down*/`, `walk/`, `svals/`, `newt/`, `starts/`, `d8/`: the walk below D 6, the singular values and the Newton tries.
  The walk below D 6.25 does not count: the ladder holds the period of its start.
- `mm/`: the same solves with multidouble's `dd_matmul` rounded once instead of `fast = true`; `table.py` compares
  them. `fast.diff` and `print.diff` are the only changes to the program. `run/nofast/` leaves newton's `--fast=1` off.
- `why/`: D 6 from several starts and two priors; `table.py` (output `table.txt`) shows SOLVED periods 8.3e-5 apart
  with printed errors of 9.9e-8.
