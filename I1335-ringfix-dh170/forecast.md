# forecast.md (#1335 ringfix), written 2027-01-01 18:08 UTC before any new number

## Part 1: the end of solution 4's last pair of rings, 3.92721 or 3.92747
- 3.92721 (RING_END_SIXTH.md, flow_ends.csv) is fitted by flow_ends.py to the rows of the set "stored" of ring_map_fourth.csv
  (D 3.91, 3.92, 3.925), whose states are interpolated in D between the stored states at D 3.9 and 4.0. 3.92747 (HIDDEN_HORIZON.md,
  core_rings_ends.csv) is the set "new", which adds states solved at D 3.92 and 3.94.
- Expectation: 3.92747 is the right one, 3.9275 +- 0.0001. The error of 3.92721 is the interpolation of the states (0.1 apart in D),
  2.6e-4, not the grid. The grid error of each (160 nodes against other nodes, harmonics 128 against 192) is below 1e-5 in D.
- A third reading from flow tables of solution 4 solved at D 3.92 and 3.925 (flow_rings.py) gives the end within 1e-4 of 3.92747.
- Confidence 80 %. What would change my mind: a flow end that lies nearer 3.9272.
- Corrections if it holds: RING_END_SIXTH.md (3.92721 -> the right one), flow_ends*.csv, relations rows, FINDINGS rows that quote it.
  Write them only after the numbers are in.

## Part 2: the mean rate 2.0492 of center_rate.csv against the mean of the tracks
- center_rate.csv's mean is over s = -ln T uniformly (T the proper time left at the center). The tracks are sampled in the flow clock
  s = -ln R, and T e^s = T/R repeats after h, so ln T = ln(T/R) - s. Both run through the same h, with different weights.
- Expectation: the mean of F over -ln T from the track of solution 4 at D = 4 equals 2.0492 to 1e-3 (85 %); the mean over the clock s
  is about 2.40 (trapezoid) and is not the same quantity. The sample mean of the track (2.32) is over its steps, which are unequal,
  so it is over nothing.
- Control: the mean with the weights of the clock in place of ln T must miss by 0.3; a mean with a wrong T/R (constant g1) must miss.

## Scores (written 2027-01-01 18:59 UTC after the runs)
| forecast | found | score |
|---|---|---|
| part 1: 3.92747 is the right end, 3.9275 +- 0.0001 (80 %) | flow rings of solution 4: pairs at D 3.9273 and 3.9274, end 3.92746 (line and parabola through D 3.925, 3.9273, 3.9274, spread 6e-7); RT set new 3.92744 to 3.92750 | met |
| the error of 3.92721 is the interpolation (2.6e-4), not the grid | stored states interpolated in D move the pair at D 3.92 by 1.5 % of its separation; grid checks below | met |
| grid error of each below 1e-5 in D | flow G2 against G1 at D 3.9273: X 5e-9 relative, end 3.92746019 on both; RT M96, nodes128, fine128b at D 3.9 equal to 9 digits | met |
| flow end within 1e-4 of 3.92747 | 3.92746 (other D choices 3.92746 to 3.92749) | met |
| part 2: mean over -ln T equals 2.0492 to 1e-3 (85 %) | 2.0492, miss -2.9e-6 (center_mean.py, 1222 samples) | met |
| mean over the clock about 2.40; sample mean 2.32 | 2.4024; 2.3178 | met |
| controls: clock weights miss by 0.3; constant g1 misses | center_mean.py selftest --mutate=clock, samples, open, g1 all exit 1; --solution=5 exits 1 (miss +1.2e-2) | met (clock weights miss by 0.35 on the real track: 2.4024 against 2.0492) |
