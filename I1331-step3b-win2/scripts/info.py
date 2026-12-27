import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/rt")
from rt_shoot import read
for p in sys.argv[1:]:
    h, z = read(p)
    z = z.sum(axis=0)
    M, mu = h["M"], z[-1]
    print(p, h["D"], M, "nodes", h["nodes"][0], h["nodes"][-1], "Delta %.8f" % (4*np.pi*mu + 2*np.pi*z[M:2*M].mean()))
