# I1331-count4-mm5: det M of solution 4 at D 4 counted over the strip of rates

Machine: mm5 (macmini-m5-pro), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1331

`r1/` is the known case (solution 2 at D 4.13125, M 32), `s1/` solution 4 at M 64, `k/` the timing runs. Each `*.log` is
`rtl10 modes STATE --beyn=re,0,a,b,points,0` (det M on the upper half of an ellipse), with 3 threads; `ell.sh TAG`
starts one and `status.txt` in each folder has the arguments and times. `forecast.md` holds the forecasts, `plan.py`
chooses the point counts, `geom.py` gives the zeros less poles an ellipse should hold, `cover.py` checks that the
ellipses cover the strip.
