import sys, math, numpy as np
N = "/home/nathan/Worktrees/choptuik-large-d/i1326-delay/solver/newmath"
sys.path[:0] = [N, N + "/../proof"]
import flow_rings as fr, flow_shell as fsh
M = fr.Metric("/home/nathan/Source/out-shellD/tab/s4_4_G2.npz"); h = M.h
sa = 0.4236 + 1.448
for X in (1e-4, 1e-3, 3e-3, 0.01, 0.0231, 0.05, 0.1, 0.3, 1.0):
    G, GX, gb, gbX, g1 = M.at(sa % h, np.array([X]))
    print(X, np.ravel(G)[0], np.ravel(gb)[0], np.ravel(g1)[0], np.ravel(gb)[0]/np.ravel(g1)[0], "C", 1-np.ravel(gb)[0]/np.ravel(G)[0])
print(open(N+"/flow_rings.py").read().split("def at")[1][:1500] if "def at" in open(N+"/flow_rings.py").read() else "")
