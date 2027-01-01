# I1326-flow6-mm5: solution 6 from D 8.25 down to 4 from the flow, and solution 4 from D 5.39 to 8

Machine: mm5 (Mac mini)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Program: solver/newmath/flow_period (Rust) of choptuik-large-d.

- `walk/`: the walk down in D on the first grid (20/24/18 points, order 50, 20 pieces): `s6_<D>_start.txt` the polynomial through the
  four nearest solved D, `s6_<D>.log` and `s6_<D>.txt` the solve; `points.csv` the solved points; `chk_*` starts checked against
  another program's periods at D 7.6 and 7.8; `walk.py` in `scripts/` runs it.
- `logs/s6_<D>_<grid>_<start>.log` and `sol/`: the checks of the accepted D (`walk` the walk's solve, `G2` 26/30/22 points, order 60,
  `hup`, `hdn` half period moved by +0.1 % and -0.1 %, `cfl25` half the time steps); `accept.sh` runs them.
- `diag/`: tries on the stalled solves (D 5.8 more Newton steps; D 5.5 on 28 pieces and with a smaller largest step; starts at D 5.35
  from other numbers of nodes). From D 5.35 down the walk takes five nodes.
- `pilot/`: the first solves; `r1/pilot_7.4_G1.log` is void (the shell passed the grid as one argument).
- A file is a solution only if its log ends in SOLVED.
- D 5, 4.5 and 4 are accepted on G2 against G3 (`accept_low.sh`, `accept_4.sh`, `d5_moved.sh`). `void_D5_G1/` holds the first
  grid's solves at D 5, which the tables leave out.
- `s4flow/`: solution 4 at 19 D from 5.39 to 8 on two grids: `log/<D>_G1.log`, `<D>_G2.log`, the starts `start_<D>.txt` (states of
  solver/rt) and the second grid's solutions `g2_<D>.txt`. `s4/`: the one moved start at D 6.35.
- `table_logs/`: the logs `flow_period.py table` read for the repository's tables (`scripts/table.sh`); the solutions of
  solutions 1 to 5 at D 4 are in raw I1326-flow-mm5 and I1326-flow-low-mm5.
- `ident/`: `probe.py` and its numbers for the six solutions at D = 4.
