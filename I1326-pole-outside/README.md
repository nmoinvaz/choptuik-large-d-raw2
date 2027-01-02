# I1326-pole-outside: a further program for DSS solutions, written without sight of this project's programs

Machine: Apple M5, macOS. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Made on 2 January 2027 for the review of the paper on field reversals (paper/reversal).

- `dss.py`: the solver, from the field equations alone: Bondi coordinates, Chebyshev points in the radius, Fourier points in the scaling time, Newton's method with the exact Jacobian. The grid ends at the past light cone.
- `bvpx.py`, `bvp.py`: the same with a grid that reaches past the cone.
- `cone.py`: how a field that is not analytic at the cone responds there. `curve2.py`: the start of solution 2, read from the curve in the paper's figure.
- `check_exact.py`, `chr.py`: the exact reversal. `pole1.py` to `pole3.py`, `qexp.py`: the residue at the center.
- `*.log`: the output of each run. `x1c.log` and `x2e.log` hold solutions 1 and 2. States in Python's pickle format are left out.

It shares with this project's programs the field equations, numpy and scipy, and the start of solution 2. It was written by another AI agent of the same project, not by an outside group.
