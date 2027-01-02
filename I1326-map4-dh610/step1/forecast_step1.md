# map4, step 1 forecast (written 2027-01-01 23:27 UTC, before any bordered solve)

Known case D = 12: walk from solution 2 to solution 3 in the plane (h, A0), with the field of solution 3 never used. Only its two numbers
h3 = 1.698123 (period 3.396246) and A3, the rms over the pieces of H at X = 0, which I read once from a D = 12 state of solution 3
made by a walk in D from the D = 4 state (walk3; its field is not a start).

| item | expectation |
|---|---|
| one bordered solve | jac 8 s + bordered LU 2 s per Newton iteration at load 15, so 4 to 5 iterations = 40 to 50 s per point |
| walk 2 to 3 | 20 to 40 points, 15 to 30 min. It succeeds with probability about 0.6; the risk is a fold where the bordered matrix is singular |
| \|s\| on the line | rises from the floor at 2, has a maximum in between, falls to the floor at 3; g = S\|s\|/(h\|x\|) from 1e-13 up to order 1e-2 |
| floor at 3 | g below 1e-11 (the D = 12 coarse zeros have mu 2e-18 to 1e-12) |
| Newton with h, A free from the last state | period 3.396246 to 1e-8 |
| small loop around 3 (radius 0.5% of h, 1% of A) | s turns once, winding +1 or -1 (the sign is that of the Jacobian of s) |
| loop of the same size halfway | winding 0 |
| control, v1 and v2 exchanged | the winding changes sign |
| stop rule | smallest singular value of the bordered matrix falls by 100 |

What would make it fail, and how I would tell: the bordered matrix becomes singular (its smallest singular value falls), or Newton
does not converge in 5 iterations at a step of 1e-3 of the line (a fold or a disconnected branch of the field).
