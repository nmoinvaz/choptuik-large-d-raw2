# forecast (2026-12-27 06:05 UTC)
Run 1: the program's own State at box 1 (D >= 2002), node 24 (smallest e, 4.9e-7), weights (sigma, x) of nk_box.py margin, one process, ulimit -v 3.5 GB.
Time: 10 to 25 minutes. Result: eps (E's radius) between 1e-9 and 1e-4 at every enclosed weight, the rise of q at most 1.0001; the lemma's bound at that eps above the rise.

# forecast (06:08 UTC)
Run 2: q_ball.py rows over boxes 1,1p,2p,3,3p (399 points, 3 processes, nice): 10 to 15 minutes. Result: lemma's bound at the weights at most 1.003 except at the smallest-e points of box 1 (large sigma), where it is up to 1.03 at eps 1e-2.

# forecast (06:20 UTC)
Run 3: q_ball.py rows with --sigma_max=0.25 (float64 fields are noise-free there), boxes 1,1p,2p,3: 5 to 8 minutes; the lemma's bound at eps 1e-2 at most 1.004 everywhere.
Run 4: q_ball.py arb (python-flint fields) at nodes 0 and 12 of box 1, 0 and 12 of box 2p, 0, 30 and 60 of box 3: 3 minutes a node, 2 processes, 10 to 15 minutes; theta 0.1 to 0.2 at every weight, bound at most 1.002.

# forecast (06:25 UTC): run 5, q_ball.py arb at node 24 of box 1p (about 4 minutes): the same table as box 1 node 24, bound at most 1.001.
Scoring of runs 1 to 4 is in REPORT.md.
