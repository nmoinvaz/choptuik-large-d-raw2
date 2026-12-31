# Forecast (axi3, written before any run of this task)

Envelope E(tau) of the l = 2 distortion f2, the largest |f2| over x = r/(u* - u) <= 1 within one unit of tau, for
eps^2 = 0.01. The runs so far followed the critical solution to tau 10.25 to 10.5.

| D | kappa | A | E at tau 4 | 6 | 8 | 10 | tau at E = 0.05 | 0.1 | 0.2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3.6 | 0.326 | 1.4e-03 | 0.005 | 0.010 | 0.019 | 0.036 | 11.0 | 13.1 | 15.2 |
| 3.5 | 0.443 | 1.5e-03 | 0.009 | 0.021 | 0.052 | 0.126 | 7.9 | 9.5 | 11.1 |
| 3.4 | 0.556 | 1.6e-03 | 0.015 | 0.045 | 0.136 | 0.414 | 6.2 | 7.4 | 8.7 |

- D = 3.6 stays linear to the end of what 16 digits reach (E below 0.05): 80 %.
- D = 3.5 passes E = 0.1 before the closest run leaves: 55 %. It does not reach 0.2: 85 %.
- D = 3.4 passes E = 0.2 before the closest run leaves: 55 %.
- Linear within a factor 1.2 while E < 0.1: 75 %. Past E = 0.1 the growth is slower than linear: 60 %.
- Past E = 0.2 the closest dispersing run only disperses: 70 %. Two centers: 8 %. It settles to a size: 5 %.
  Not decided (the run fails): the rest.
- Among even l, l = 2 wins at all three D (at D = 3.5: kappa 0.443, against 0.300 for l = 4, 0.241 for l = 6 and 0.201
  for l = 8). l = 4 and up follow as powers of f2, and their own modes, seeded at order eps^4 and above, stay below f2.
- Round data at D = 3.5 and 3.4 give the echo period within 0.01 of solutions_all_D.csv at 60 nodes: 70 %.

## Rules fixed now

- The 2 m / r >= 0.85 stop is trusted for the side of a bisection only while the largest |f2| anywhere in that run, up
  to the stop, is at most 0.02. Past that, only runs below the threshold are used, and p* is called the largest
  amplitude seen to disperse, not a threshold.
- A run that ends on a NaN (undecided_nan or black_hole_nan), at the edge or at the step limit is no side of a bracket.
- A statement about what the distortion does is made only if 60 nodes with l to 16 and 80 nodes with l to 24 both show
  it.
