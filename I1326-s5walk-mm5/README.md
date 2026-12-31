# I1326-s5walk-mm5: solution 5 walked from D 6 toward D 4 in Reiterer and Trubowitz's form

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: forecasts and their scores.
- `probe/`: the scripts of the forecasts and of the start predictions, with their output.
- `exact/`, `fast/`: states (`.rts`) and logs of the two settings; `point.sh` is the command of each point
  (`point.sh DIR NAME START exact|fast THREADS`), with the program `rtshoot` of the code repository (the build
  `rtl10` of the low5 task, sizes 128, 192 and 256 compiled).
