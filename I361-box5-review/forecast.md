# Forecast (written 2026-12-26 before any run of mine; start 23:13 UTC)

Z leaves 3.7 %. Two places where an error is most likely:

1. The step from the nodes to the box for the near columns (0.9076 at nodes -> 0.9626). It rests on ONE
   ellipse bound B, taken at the middle sample (node 30, e = 5.4154e-3), and then used for the whole
   range, with eps 5.8e-4 at ellipse 10, degree 13. The range goes down to D 175, where the near columns
   are larger than at the middle (nodes' maximum 0.9076 vs 0.8667 at node 30). B must bound the columns
   on the ellipse for the whole range, not only around e_c. If B is measured at the middle and the function
   grows toward e = 1/173 (fields larger), eps could be too small. Prediction: my own B at node 30
   reproduces the program's (it is the same method), the program's eps is not smaller than mine, and
   the verdict has room: eps could be 10x larger before Z reaches 1 (1 - Z = 0.037, eps/cos is 6e-4).
   The real danger is the gap between the node maximum and the interpolation, i.e. the cos factor
   1.059 and d = 13 chosen from ellipse 10.
2. The high harmonics above M2 = 161 (0.8482, and the program raised M2 from 131 to 161 for this):
   a bound whose slack depends on x = (M2+2-s) w and on e-part, with e up to 1/173 (largest e of all
   boxes) so the e-part is larger than in box 4. Prediction: the program's value is >= mine at every
   node, and the margin is 12 %, so not the failure point.
Other candidates (ranked lower): tau (2.1e-4, all of it float rounding of X', so no weight matters;
Z could take tV 80x larger), the join at e = 1/198 (box 4's polynomial built from recomputed centers,
box 4's ball 7.1e-13 > box 5's 6.0e-13), and nk_point.py in the repository (it is NOT the file of
127a62bd8: later options --tj, --fresh, --damp, --chain; the default path may have changed).
Expected verdict: the claim stands for every D in [175, 200]; findings only wording/gap.

## Run forecasts (written 23:24 UTC)
- cone_range run (done, 4 min): predicted e m^2 about 0.013 at e = 1/173 (m about 1.52), factor about 3 below rho. Result: 0.013273, factor 3.017. As forecast.
- center (4 points, 3 procs, about 4 min): |F| about 1e-15 or below at all four e, below the program's R at the nodes (8.8e-15).
- wide at nodes 0,1,2,3,4,10,20,30,45,60 (30 points, 3 procs, 15 to 25 min): my wide below the program's at all points;
  the ratio closest to 1 at nodes 0 to 3 (about 0.95 to 0.98, since the program's value is the max 0.8482 there).

## Scores (23:40 UTC)
- center: forecast |F| ~1e-15 below R at the nodes. Result 9.7e-16 (D 175), 8.7e-16 (D 200), 9.4e-16, 8.9e-16. Scored: as forecast.
- wide (30 points): forecast ratio 0.95-0.98 at nodes 0-3. Result 0.931 at node 0, 0.967 at node 60 (largest); the program is above mine at every point. Scored: right sign, ratio at node 0 lower than forecast (mine 0.7897 vs 0.8481).
- Places most likely to be wrong (forecast): the ellipse bound B (not reproducible: X.npy missing; room 419x) and the high harmonics (reproduced below the program's, 7 % under). tau (not forecast to matter) is the one with a hidden dependence: tF depends on the weight 1.25 (with 1.15 only it would be 5e-10, 1.8e4 times the room).
