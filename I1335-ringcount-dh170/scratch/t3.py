import sys
sys.argv=[sys.argv[0]]
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import numpy as np, ring_count as RC, flow_rings as FR
M = FR.Metric("/home/nathan/Source/out-ringcount/met10/s5_3.7_G1.npz")
print(M.w0, M.nc)
for z,ref in [((0.004559059919,282.1619373),(3.717974393,31.13444969)),((0.01968924664,120.3894865),(4.140605231,-1180.683857)),((0.004824249824,338.0715123),(3.708893931,-13.42007611))]:
    r = RC.flow_solve(M, RC.flow_nodes(M, z, 32))
    print(r["X"], r["turns"], r["trace"], "ref", ref, "dturns %.1e dtrace rel %.1e"%(r["turns"]-ref[0], r["trace"]/ref[1]-1), r["rotation"])
