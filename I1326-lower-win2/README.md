# I1326-lower-win2: logs of the growing modes from the lower solutions, next order and echo

desktop-pc (win2). https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-lower, `solver/newmath/no_echo_lower_next.py` and `solver/newmath/echo_lower.py`.

| file | command |
|---|---|
| pairs.log | no_echo_lower_next.py pairs 11 12 13 14 15 16 17 18 19 20 --procs=4 |
| pairs_cut.log | pairs 14 17 18 20 --cut=1.25 --procs=3 |
| pairs_drop.log | pairs 12 --mutate=drop |
| modes.log | modes 10:160:1,2,3,4 12:200:1,2,3,4,6 15:250:1,2,3,4,6 20:340:1,2,3,4,6 29:520:1..10 43:780:1..12 73:1300:1..4 |
| modes73.log | modes 73:1300:1..18 |
| straightprocs.log, straightmutatelevelprocs.log | straight --procs=3, without and with --mutate=level |
| planted.log, plantedmutatesign.log | planted, without and with --mutate=sign |
| forecast.md | forecasts, written before the runs, and their scores |
| modes_cut.log | modes 29:520:1,4,8,10 43:780:1,4,8,12 --cut=1.25 --procs=2 |
| center.log, exponent.log, beyond.log, turning.log, compare.log, finite.log | the command of no_echo_lower_next.py of the same name |
| echo.log | echo_lower.py |
