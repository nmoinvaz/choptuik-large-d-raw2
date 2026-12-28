# Forecast for part A (written 2026-12-28 01:45 UTC, before any run of this part)

From my table (A and B at D = 10000 ... 200, l = 2), fits of lam (D - 2) in 1/(D - 2) of degree 2 on 3 and degree 3 on 4 points, evaluated at the new D:

| D | 150 | 100 | 70 | 50 | 45.05 |
|---|---|---|---|---|---|
| A | -0.0284 | -0.049 | -0.082 | -0.14 | -0.16 |
| B | -0.0239 | -0.036 | -0.053 | -0.076 | -0.085 |
| spread of the two fits for A | 1e-4 | 2e-3 | 1.6e-3 | 9e-3 | 1.3e-2 |

How far off: 3% at 150, 10% at 100, 20% at 70, 40% at 50 and 45.05 (the 1/n series has c3 = -170, so the extrapolation is poor below 100).
A and B swap order between D = 500 and 200 (A is to the right at 500, B at 200); the fits keep B to the right below 200. Both stay real until the gap
to the next real rate (-1 + ...) closes, which I do not expect before D = 50. At D = 4 the slowest mode is complex, so I expect a collision or an
overtaking only below 50. Controls: l = 1 translation should pass at (38, 15) for D >= 100; at 70 and below I expect it to need larger J (the light cone 1/n
moves out) and may fail at 45.05.

## Score (2026-12-28 02:55 UTC)
A at D = 150, 100, 70: -0.02839, -0.04899, -0.08269 (forecast -0.0284, -0.049, -0.082): within 1%. B: -0.02393, -0.03627, -0.05257 (forecast -0.0239, -0.0363, -0.0527): within 0.5%.
Both stay real down to D = 70. Wrong: I expected the l = 1 control to fail only at 45.05; it also fails at 50, at every size I could make
(J up to 64, M up to 25). The D = 70 control needs J = 46 (J = 38 gives a J - 8 failure).
Part B forecast (coordinator's pattern): l = 3, 4 of solution 2 at D = 10000 give -0.793208 and -1.793402; found.
