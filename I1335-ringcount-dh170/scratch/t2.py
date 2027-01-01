import sys
sys.argv=[sys.argv[0]]
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import numpy as np, ring_count as RC, flow_rings as FR
MET = "/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/"
M = FR.Metric(MET+"s5_3.7_G1.npz")
for z in [(0.004559059919,282.1619373),(0.01968924664,120.3894865)]:
    ln = RC.flow_nodes(M, z, 16)
    for seg in (16,32):
        ln = RC.flow_nodes(M, z, seg) if seg!=16 else ln
        r = RC.flow_solve(M, ln)
        print(seg, None if r is None else {k:v for k,v in r.items() if k!="nodes"})
