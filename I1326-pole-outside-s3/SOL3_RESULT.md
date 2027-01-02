# Solution 3 at D = 4 past the cone, double precision: NOT DECIDED (run 2027-01-02, 05:08 to 05:50 UTC by the clock; expectations in SOL3_PREDICTION.md)

Start: my solution 2, its rate on the cone bent to the stored rate of solution 3. The stored solution is the start, so nothing below is a check of it.

| grid (tau steps x points, outer edge) | Delta | residual | smallest sv | tail | tail/sv |
|---|---|---|---|---|---|
| 32 x 107, 1.1 | 11.324937 | 3.0e-8 | 1.4e-11 | 2.2e-8 | 1.5e3 |
| 32 x 107, 1.2 | 11.324873 | 1.4e-7 | 1.6e-10 | 2.1e-8 | 1.3e2 |
| 44 x 141, 1.1 | 11.324972 | 6.5e-9 | 2.5e-12 | 9.5e-10 | 3.8e2 |
| 38 x 141, 1.18 | 11.325070 | 3.5e-8 | 5.1e-12 | 5.1e-9 | 9.9e2 |
| 32 x 107, 1.2, period HELD at 11.33617 | held | 1.3e-7 | | | |
| 32 x 107, 1.2, period HELD at 11.31357 | held | 1.1e-7 | | | |

The last two rows decide: 0.1 percent off, the residual is as small as at the stored period. The agreement of the first four rows with 11.324972 is the start repeated.
None is a converged solution: plain Newton from them leaves at once (steps of order 1 asked along the weakest directions). A zero on a coarse grid, Delta 11.48 with W/w-1 = -0.24 percent, was false.

Wall: at 141 points 6 singular values are below 1e-10, the smallest 2.5e-12 to 5e-12. Along it Delta moves by about 5e9 per unit of residual. An error of 1e-3 in Delta needs truncation and rounding
below 2e-13, which is my rounding floor (2e-13 to 1e-12); 1e-5 needs 2e-15. So at about 190 points (estimate from solution 2, tail 10 times smaller per 15 points) double precision could give 1e-3 to 1e-2 at best.

Control, solution 2 at D = 4 (32 x 106, 1.2): held 0.1 percent off (7.70402) the residual stays at 3.5e-10 against 1e-12 free; released, the period returns to 7.69662, the value of the same grid
without the detour. tail/sv is 0.9 to 1.4 at 106 points, 0.2 at 121, 0.03 to 0.08 at 136. Delta at 136 points: 7.6963102 (edge 1.1), 7.6963016 (1.2); stored 7.6963085. Solution 2 is determined.

Correction to my first report: my stop rule (residual below 1e-10) was too weak for solution 2, the held period passes it (polish.py goes to the floor). Solution 2 again on three grids each:
D = 5: Delta 5.91811 to 5.91817, W -0.698; D = 6: 4.8470 to 4.8472, +1.728 to +1.729; D = 7: 4.1950 to 4.1961, +5.319 to +5.324 percent. Table II holds in its printed digits; my third decimals at D = 7 did not.

Files: get3.py, bend3.py, bend3b.py, bend3c.py, coneup.py, lmq.py, lmf.py, nw.py, svr.py, sig.py, ref3.py, arc3.py, curve3.py, polish.py and their .log files.
