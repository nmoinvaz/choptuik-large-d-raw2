# I1326-flow67-dh610: solutions 6 and 7 followed toward low D with the flow program, and the checks of the closing matrix

Machine dh610-fedora (Fedora, 6 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `r1`, `r2`: runs of the Python flow program with a ridge (EPS 1e-3). VOID as periods: the ridge keeps h at its start.
- `r3`: plain solves (EPS 0) in float64 that do not decide h, and `cond*.log`, the singular values of the closing matrix
  (`scripts/cond.py`, solution 4 at D 5 and solution 5 at D 7, 14 to 56 pieces).
- `r4`: the double-double program (`flow_period`, solver/newmath/flow_period on the branch wip/i1326-flow5) on solution 5
  at D 7 and solution 4 at D 5, starts at dh 0 and +-0.1 %, two grids and 20, 24, 28 pieces.
- `r5` on: solutions 6 and 7 with the same program. Each solution is a text file of the program (`sol_*.txt`) with its log.
- `forecast.md`: the forecasts and their scores. `scripts/`: the drivers.
