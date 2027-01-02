# forecast.md (#1335 ringfifth), written before any solve of this task

Written 2027-01-01 22:2x UTC. Basis: ring_count_rings.csv, ring_count_ends.csv, swings4.csv (out-ringcount), R105, R106, R108, R123.

## Solution 5, D 3.515 and 3.45 (the flow states are solved first; the rings are searched after)
- Turns of light in half a period on the ray of pair m at the end of the pair, solution 5: m = 0 3.249, m = 1 3.5675
  (quadratic through the four nearest D). Solution 4 steps between neighbors are 0.72 (m 1 to 2) and 0.69 (m 2 to 3).
  The ray of pair 2 has 4.264 turns at D 3.5 and loses about 6.5 turns per unit D (as the ray of pair 1: 4.724 at 3.5,
  4.514 at 3.533).
- Forecast: the step from m = 1 to m = 2 is 0.58 +- 0.08, so the ray has 4.15 +- 0.08 turns at the end and the end of
  pair 2 is at D = 3.5 + (4.264 - 4.15)/6.5 = 3.518 +- 0.012.
- Bars that can fail: pair 2 is present at D 3.515 (probability 0.65) and absent at 3.533 (already seen: no ring there).
  If present at 3.515 its partner has rotation between 2.0 and 2.43 (the partner is 2.4291 at D 3.5 and must fall to 2.0
  at the fold) and the ray trace lies between 2 and 7.26. If absent, the end is in (3.5, 3.515).
- The end to 1e-3: the fold is read from the squared distance of the pair, as in ring_count.py (order spread is the +-).
  Met if the end lies within 0.012 of 3.518 and the spread is below 1e-3.
- R105 (whole rotation at the fold) holds by construction, so it is not a test at a fold; it is a test only where the
  partner has an elliptic window through which rotation is followed down to 2 (partner at D 3.515 if present).
- D 3.45 (two grids): count of pairs = 3 (m = 0, 1, 2). The ends of solution 5 lie above those of solution 4 by 0.013,
  0.094 and 0.13 (m = 0, 1, 2), so the end of pair 3 of solution 5 is 3.37 +- 0.04 and pair 3 is not there yet
  (probability 0.75). The rays of pair 2 have 5.3 +- 0.3 turns at D 3.45.

## Solution 4, D 3.10 and 3.08 (the swings n of the averaged ring, ham average, swings4.csv)
- Swings n at D 3.15 are 3.680; a quadratic or cubic through the four to six nearest D gives n(3.10) = 3.98 to 3.99
  and n(3.08) = 4.11 to 4.13.
- The pair m exists while n - m exceeds its end value delta_m (0.69, 0.57, 0.39 for m = 1, 2, 3; falling by 0.12 to
  0.18 a step). So delta_4 = 0.25 +- 0.07 and the pair is born where n = 4.25 +- 0.07: D = 3.062 +- 0.010 by the fits
  (range over order and length 3.058 to 3.064), with the note's 3.07 to 3.09 from two other back-tests. I put the end
  at 3.07 +- 0.02.
- Turns of light on the ray of pair m at the end: m = 1, 2, 3 at 3.096, 3.814, 4.5075; steps 0.72, 0.69. For pair 4
  5.19 +- 0.10.
- Bars that can fail: D 3.10: four pairs, no fifth (probability 0.75; n < 4 there, so pair 4, whose rotation would
  be 4, cannot be). D 3.08: the fifth pair is present with probability 0.30 (end above 3.08); n = 4.12 there, so if a
  fifth pair is there its ray has rotation 4 and its partner rotation between 4 and 4.12 + 0.1.
- If the fifth pair is found at D 3.08 its end is read from the squared distance with D 3.08 and the next D; with one D
  only a bracket is quoted.

## Added 2027-01-02 03:15 UTC, before any second-grid ring search
- Bar for the second grid (G2, n0 26 nn 30 nf 22 k 60) against the first (G1), same rings, same D: relative difference of X and
  of P below 1e-4, of the trace below 1e-3, and the same set of rings (pair 2 absent at D 3.515, present at D 3.507 and 3.45,
  no pair 3 at D 3.45 in the window net). A ring set that differs, or a trace off by more than 1e-3, is reported as a grid
  effect, and the end of pair 2 is then quoted with the spread between the grids.
- Bar for the end of pair 2: fold orders 1 to 3 within 1e-3 of each other (met so far: 3.5087, 3.5086, 3.5086) and the solve at
  D 3.5095 agrees with the fold, that is, no pair 2 there. If the pair is found at 3.5095, the fold is low by at least 5e-4
  and the partner zero (3.5102) is the better estimate.
- Pair 3 at D 3.45: ray turns at the end of each pair of solution 5 are about 3.25, 3.56, 4.23 (m = 0, 1, 2), and the pair 2 ray
  gains about 5 turns per unit D at D 3.45 with a rising slope. Taking 4.9 ± 0.3 turns at the end of pair 3 puts its end at
  D 3.37 ± 0.03, below 3.45: absent at 3.45, 80 %.
