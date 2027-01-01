# I1331-decay1-dh370: decay rates of solution 1 over D 4 to 12, a D 4 tuned collapse, and the fits of the runs at D 12

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Made by the scripts in `solver/newmath/decay1/` on branch wip/i1331-decay1 of the code repository, and by
`solver/newmath/flow_period` and `solver/newmath/growth_low_d.py`. The notes are `notes/DECAY_SOLUTION1.md`.

- `walk/`: the states of solution 1 over D (`s1_<D>_G1.txt`), their solve and predict logs, and the walk scripts. `void1` to `void4`
  are failed attempts (D 4.5, 9, 10.5, 10.75 with the default `it=10`); `p_s1_*` are the predicted starts.
- `r1/`, `r2/`: rates CSVs and logs, one per state and quadrature grid (`s1_<D>_G1_<grid>`; grids a, b, c, d, e, g at every D, h, i, j
  at D 9 to 12), the drivers, `all.csv` (collected) and the settled tables (`settled_abeghij2.csv`, `settled_abeghij5.csv`, the bars 2e-3
  and 5e-3). `r2/void_notsolved_10.5/` holds rates on a state that did not solve: void.
- `s5/`: `family_referee.py modes` at D 4 (logs).
- `ev/`: the D 4 collapse ladder (`b1/` brackets and the final runs as .npz, `chain.sh`, `chain.out`), the controls of `collapse_d4.py`
  (`chk/`; `chk/void1` and `chk/void2` are the two runs that failed before the check was corrected), `approach.txt`, `extrap.txt`,
  `aim_fit*.csv`, `controls.txt` (each control with its exit code).
- `forecast.md`: the forecasts, written before the runs they name.
