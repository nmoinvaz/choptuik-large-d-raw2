# I1326-kinkrate-dh370: a kink at the light cone, planted and evolved on solutions 1 and 2; grid rates of solutions 5 and 6

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch `wip/i1326-kinkrate` of choptuik-large-d, `solver/newmath/kinkrate/`; notes: `notes/KINK_RATE.md`.

- `in/`: the flow_period states used (D 4).
- `ev2/`: `kink_evolve.py run` outputs, `k_s<sol>_s<s>_o<outer>.csv` and logs; `summary_o384.csv`, `summary_o192.csv` (the `summary`
  command); `summary_mut.csv` holds the last mutation control only; `thr_*` is the grid that passes the cone, `adv_*` the advect control.
  `conv_*` and `pilot*` are partial or pilot runs.
- `gl/`: growth_low_d `rates` for solution 6 at D 4 (grids e, a) and the log of the grid-d crash; `grid_rates_table.csv`.
- `ev/controls.txt`: every check and control with command, last lines and exit code.
- `forecast.md`: the forecast, written before the runs. `ctl.sh`, `queue.sh`, `queue.txt`: the drivers.
