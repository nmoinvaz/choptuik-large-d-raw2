# I1331-count4-mm5: det M of solution 4 at D 4 counted over the strip of rates

Machine: mm5 (macmini-m5-pro), issue https://github.com/nmoinvaz/choptuik-large-d/issues/1331

`r1/` is the known case (solution 2 at D 4.13125, M 32), `s1/` solution 4 at M 64, `k/` the timing runs. Each `*.log` is
`rtl10 modes STATE --beyn=re,0,a,b,points,0` (det M on the upper half of an ellipse), with 3 threads; `ell.sh TAG`
starts one and `status.txt` in each folder has the arguments and times. `forecast.md` holds the forecasts, `plan.py`
chooses the point counts, `geom.py` gives the zeros less poles an ellipse should hold, `cover.py` checks that the
ellipses cover the strip.

`locate.py` places the zeros beyond the known ones from moments of d log det on an ellipse's points, and `locate2.py` does
so where points were added (`x1/`, made by `pts.sh`). `v1/` holds the vectors at M 64 of the two zeros beyond the seven
and the determinants on the line Im 0.5 (`axis.sh`), `v2/` a lift to M 96 that was refused (the nodes differ), `v3/`
the Newton steps at M 96 from random vectors (`m96.sh`, `rand.py`), `v4/` vectors at rates below 0.45 (`vq.sh`,
`vec.sh`), and `b1/` the counts on two rectangles there (`box.sh`).

`v5/`, `v6/` and `v7/` are further Newton runs on M 96 from random vectors, three steps to a round (`m96q.sh`): rates 0.104
and the gauge rate in `v5/`, 0.087 in `v6/` (its third round was stopped after the second left the start) and `v7/`.
`boxcheck.py` applies the table's rule to a rectangle that holds the gauge rate, which `check` cannot take at M 64 (its
rate is 3.2e-6 from mu there, the bar 1e-6); `k/boxcheck_*.log` are its controls.

`v8/` to `v12/` are the last tries at the two lowest zeros: more Newton runs on M 96 (`v8/`, `v10/`), a second search for
the lowest zero on M 64 (`v9/`), and `--beyn` circles on M 96 (`v11/` at 0.087, `v12/` at 0.030); `peek.py` prints every
estimate of a circle, inside it or not. No 96-point run settles on the zeros 0.030+0.209i or 0.087+0.441i.
`knownrings.py` applies `check`'s ellipse rule to the known case; `k/` also holds the logs of `check`, its mutations and
the lints.
