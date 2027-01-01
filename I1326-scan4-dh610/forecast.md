# scan4 forecast (written 2027-01-01 16:34 UTC, before the D = 4 sweep)

Timings so far (coarse grid n0 14, nn 16, nf 12, k 30; 20 pieces; machine load about 11 on 20 cores):

| item | measured |
|---|---|
| Newton solve of solution 1 to 6, coarse, 2 threads | 12, 20, 35, 61, 58, 110 s |
| one `jac` (residual and piece matrices), 10 pieces, 1 thread | 7 s |
| one h step of the minimizer, 10 pieces | 75 to 140 s |

## Time
The D = 4 sweep is 12 branches (6 solutions, down and up), 13 to 15 steps of dh 0.1 each, about 170 steps. At 100 to 200 s a
step and 8 jobs, it takes 40 to 90 min. The D = 12 walk of solutions 2 and 4 (the start states) and its scan come on top:
1 to 2 h. Everything else (blends, controls, finer grids, notes): 2 h. Total forecast 5 h of the 8 h.

## Result
- mu(h) is zero (to the floor, 1e-13 on these coarse grids) at the six known periods and at no other h.
- Between two neighboring solutions the branches from the two sides rise to one maximum each, and they cross or meet.
  One maximum between neighbors.
- No zero below period 3.445 (half period 1.7227): mu rises monotonically from solution 1 toward smaller h.
- D = 12: the scan from solutions 2 and 4 reaches solution 3 (period 3.396246) without being told.

## What counts as a seventh solution
A zero of mu at a period that is not one of the six, found on the coarse grid and then confirmed by all of these:
- mu below 1e-10 on two finer grids (n0 20 / nn 24 / nf 18 / k 50 with 20 pieces, and the same with 30 pieces);
- `flow_period solve` converges from starts moved to both sides of the period on both grids, to the same period to 1e-9;
- the drift per unit residual of the period is printed and bounded (multisolver WeakPairs::drift);
- the field is not a known solution under the time shift or the sign flip (its H at the cone differs from all six).
A dip of mu that stays above 1e-6 on the fine grids is a local minimum, not a solution.
