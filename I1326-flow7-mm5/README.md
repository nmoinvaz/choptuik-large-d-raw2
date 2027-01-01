# I1326-flow7-mm5: solution 7 walked down in D with the flow program

Machine macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `sol/`: the states. `s7_<D>_G1.txt` and `_W.txt` are the walk's, `_G2_up`, `_G3_down` and the like are the accepting solves.
- `logs/`: one log per solve, `s7_<D>_<grid>_<start>.log`. `*.failed` are solves that did not converge. Walk steps were then halved. `s7_5_G3_down_tol1e-10.failed` is an accepting solve whose corrections stalled near 1e-9, solved again with tol 3e-9.
- `walk*.log`, `moved*.log`: what the drivers printed. The walk stopped at D 4.69.
- `in/`, `known/`: solution 6 at D 7, the known case, and its two solves.
- `d93/`: the logs of the start at D 9.3, from `I1326-flow67-dh610/r8/g1/sol_9.3_g.txt`.
- `construction/`: the logs of the starts built from two shorter solutions, which did not work.
- `rates/`: the mode counts, D 5 and 6 under `rates/k7/`.
- `drift.log`: how far the period can move per unit of residual, D 5, 6, 7 and 9.3.
- `grid/`: what a finer grid does to the period, and the G1 state at D 5.7925, which is 1.4e-4 off.
- `forecast.md`: the forecasts, written before the runs, and their scores.

The commands are in notes/FLOW_SEVEN.md of the code repository, section "Reproduce".
