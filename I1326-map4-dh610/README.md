# I1326-map4-dh610: step 1 of the bordered (h, A0) map at D = 12, solution 2 toward solution 3 (failed at a wall)

Machine: dh610-fedora (Fedora, 6 threads at nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: `solver/newmath/plane_map4.py` on branch `wip/i1326-map4`. Grid c20 (`pieces=20 n0=14 nn=16 nf=12 k=30`), D = 12.

- `step1/s2_c20.txt`, `step1/s3_c20_D12.txt`: the start state (solution 2) and the D = 12 state of solution 3 (only its h and A0 are used by the walk).
- `step1/frame2p/`: the frame at solution 2 (`frame.npz`).
- `step1/walk23_fine/`: the last walk (plane frame tilted at most 0.03 rad per point, steps of 0.004 to 0.008 in the line parameter, wall at 0.063), `points.csv` and `states/` of every converged point.
- `step1/walk23_plane/` (plane frame, steps 0.01 to 0.03, wall at line parameter 0.088), `step1/walk23_slow/` (plane frame tilted at most 0.05 rad per point, wall at 0.062) and `step1/loop2_plane/` (loop around solution 2 with the plane frame, wall at angle 3.0 of 6.28).
- `step1/*.log`, `step1/forecast_step1.md`: logs and the forecast written before the first solve.

Raw files of earlier attempts with other frame rules are not kept. A state in `states/` can only be reloaded in a new server at a different per-piece layout, so the frames saved beside them are usable only in the session that made them.
