# I1326-flow7-mm5: solution 7 walked down in D with the flow program

Machine macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `sol/`: the states. `s7_<D>_G1.txt` is the walk's, `_G2_up`, `_G3_down` and the like are the accepting solves.
- `logs/`: one log per solve, `s7_<D>_<grid>_<start>.log`. `*.failed` are walk steps that did not converge and were halved.
- `walk*.log`, `moved*.log`: what the drivers printed.
- `in/`, `known/`: solution 6 at D 7, the known case, and its two solves.
- `d93/`: the logs of the start at D 9.3, from `I1326-flow67-dh610/r8/g1/sol_9.3_g.txt`.
- `construction/`: the logs of the starts built from two shorter solutions, which did not work.
- `rates/`: the mode counts.
- `forecast.md`: the forecasts, written before the runs, and their scores.

The commands are in notes/FLOW_SEVEN.md of the code repository, section "Reproduce".
