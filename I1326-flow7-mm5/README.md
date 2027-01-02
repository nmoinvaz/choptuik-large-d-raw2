# I1326-flow7-mm5: solution 7 walked down in D with the flow program

Machine macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `sol/`: the states. `s7_<D>_G1.txt` and `_W.txt` are the walk's, `_G2_up`, `_G3_down` and the like are the accepting solves.
- `logs/`: one log per solve, `s7_<D>_<grid>_<start>.log`. `*.failed` are solves that did not converge. Walk steps were then halved. `s7_5_G3_down_tol1e-10.failed` is an accepting solve whose corrections stalled near 1e-9, solved again with tol 3e-9.
- `walk*.log`, `moved*.log`: what the drivers printed. The first walk stopped at D 4.69. `walk_q.log` is the walk below it with the two acceptance rules of `flow_seven.patch`, which stopped at D 4.6166.
- `in/`, `known/`: solution 6 at D 7, the known case, and its two solves.
- `d93/`: the logs of the start at D 9.3, from `I1326-flow67-dh610/r8/g1/sol_9.3_g.txt`.
- `construction/`: the logs of the starts built from two shorter solutions, which did not work.
- `rates/`: the mode counts, D 5 and 6 under `rates/k7/`.
- `drift.log`: how far the period can move per unit of residual, D 5, 6, 7 and 9.3.
- `grid/`: what a finer grid does to the period, and the G1 state at D 5.7925, which is 1.4e-4 off.
- `stall/`: the runs that found the cause of the stall at D 4.6848 (notes/FLOW_SEVEN.md section 4): logs of the program as it is, with 40 pieces, on grid G2, with every full step taken (`_full`), with the second engine (`_multi`), with the rules (`_drop`) and with them off (`_damp`). `probe_*.log` are the residual left by a step of length lambda beyond the linear part, from a probe command (`probe.diff`). `sharp.csv` and `sharp.py` compare solutions 6 and 7 near D 4.7.
- The accepting solves at D 4.69 and 4.7668: `logs/s7_4.69_G2_up.log` and `s7_4.7668_G2_up.log` converge. The G3 solves from a period moved down do not, with `drop=10` (`_G3_down.failed`) or with `full=1e-5` as well (`_G3_down_full.failed`).
- `patch.sha256`: the `flow_seven.patch` behind the solves that pass `drop` and `full`. The runs before `full` was added used the same patch without that rule.
- `stallfinal/` and `stall_final.log`, `stall_damp.log`: the stall check and its control with the committed patch.
- `forecast.md`: the forecasts, written before the runs, and their scores.

The commands are in notes/FLOW_SEVEN.md of the code repository, section "Reproduce".
