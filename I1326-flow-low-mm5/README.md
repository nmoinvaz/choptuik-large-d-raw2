# I1326-flow-low-mm5: solution 5 at D 5 and below and solutions 1 to 3 at D 4 from the flow, in double-double

Machine: mm5 (Mac mini); solutions 1 to 3 at D 4 on the Mac laptop
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Program: solver/newmath/flow_period (Rust) of choptuik-large-d; `python3 solver/newmath/flow_period.py table DIR` with this folder as DIR
writes solver/newmath/flow_period.csv, flow_period_solves.csv and flow_period_newton.csv.

- `logs/s<solution>_<D>_<grid>_<start>.log`: one log per solve. Grids G1 (20/24/18 points, order 50), G2 (26/30/22, 60), G3 (28/36/26, 64, 24
  pieces). Starts: `up`, `dn` the period moved by +0.003 and -0.003 with the field moved along D; `hup`, `hdn` only h moved;
  `state` a stored state; `walk` the polynomial in D through solved neighbors; `cfl25` half the time steps, started from the solution.
- `sol/`: the solutions, `w5_<D>.txt` and `w4_<D>.txt` those of the way down (format: README of the crate).
