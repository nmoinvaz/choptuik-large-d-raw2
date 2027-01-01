# forecast, delay of the strongest gravity (#1326, task 3)

Written 2027-01-01 15:39 UTC, before any computation beyond reading flow_shell.py, flow_shell_states.csv and the notes.

Measured (flow_shell_states.csv, column lag = delay - shell_clock(ln X_core), clock -ln R): 1.29 (D 3.5), 1.29 (4), 1.22-1.24 (5),
1.25 (6); solutions 3 to 6 within 1.4 % at one D. So at one D the lag does not depend on the solution, only on D.

Bar, set now: a lead passes at a D when its value, with nothing fitted, is within 0.05 of the mean lag of solutions 3 to 6 at that D
(the scatter over solutions is at most 0.018). A lead passes when it passes at D 3.5, 4, 5 and 6 and has the non-monotone D shape
(minimum near D 5.4, 1.22). A lead that only restates the lag through another measured number is a reduction, not a derivation.

| lead | what it says | forecast | P(pass) |
| :-- | :-- | :-- | :-- |
| 1 turnaround of the center's rate (R096) | the peak of 2m/r in the core is when the momentary self-similar core of rate F(t) has its largest C; F(t) is read from the states | reduction only: the peak sits near the minimum of F within 0.1 in clock; no formula for F(t) exists (CENTER_FLIP.md verdict), so no value with nothing fitted | 0.10 |
| 2 center's own equation (CENTER_FLIP.md) | the center's reversal is a bounce and the period is held by smoothness on the cone: no closed equation for F | cannot give a delay; fails by construction | 0.05 |
| 3 light-ray round trip in the core metric | shell to center and back along rays of the self-similar core | the crossing time is a few core radii, the lag is about 100 core radii at D 4 (R/r_c = 1/X_core = 43 to 450 of cone radii against core size); wrong size by an order | 0.10 |
| 4 (mine) constants of the exact reversal, w = 2 arcoth s, 1/n, ln 2/n | lag from the shell formula alone | w is 1.49, 1.32, 1.10, 0.96 at D 3.5, 4, 5, 6; the lag is not monotone in D; fails at D 5 and 6 | 0.05 |

Expected outcome: the measured lag depends on D only through the core's own gravity (C_peak, also the same for all solutions at one D),
and no lead gives it with nothing fitted. Most likely result: failed leads plus a narrowed statement of what the delay depends on.
