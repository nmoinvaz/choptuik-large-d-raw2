# I1326-flow6-mm5: solution 6 from D 7.4 down toward D = 4 from the flow, in double-double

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
