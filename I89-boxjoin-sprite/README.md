# I89-boxjoin-sprite: centers, specs and logs of the end joins and of the light cone test for the new box e in [1/173, 1/98]

Machine: sprite (Fly, x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89
Branch wip/i89-boxjoin of the main repository (solver/inner_conv/far_box_ends.py, far_box_cone.py, proof/A_far_box_ends.md).

- `centers/`: nk_point.py float64 centers (rho 41/1024, J 76, M 31, Jc 130, Mc 71, M2 161) at D 300, 250, 200, 175 (c<D>.json), at the 7 Chebyshev nodes of
  [1/173, 1/98] (node7_<k>.json, k = 0 is the largest e), at the e of node 0 of D150nodes (d150_node0.json) and at e = float(1/98) (d100.json);
  test_poly7.json is far_box_cone.py nkpoly's polynomial through the seven nodes.
- `specs/`: the spec files of far_box_ends.py (their paths are absolute paths of the machine: the inputs c90_73r_90_100.npz, c90_73_90_100.npz,
  box4_poly.json and box5_poly.json are those of the task folder, with the sha256 in the specs); d150_cheb13.npz and d150_cheb6.npz are mkcheb's files.
- `logs/`: the walks (chain.sh, nodes.sh, node_one.sh, d150.sh, d100.sh and their logs), `logs_ends/` (every far_box_ends.py command with its exit code on the last line),
  `logs_cone/` (far_box_cone.py check and its mutations), cone_box5.log and cone_test7*.log with their json, refusals.py and refusals.log, forecast.md.
