"""scratch: vector_waves.py rates with the edge stencils of the last m nodes narrowed to centered ones (--edge=narrow)"""
import sys, numpy as np, scipy.sparse as sp
sys.argv = [sys.argv[0], "rates"] + sys.argv[1:]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sph3b/solver/newmath")
import vector_waves as vw, ring_waves as rw
from ring_waves import fd_weights

def stencils(s, order, m, l):
    N, h = s.N, s.h; out = []
    for d in (1, 2):
        R, C, V = [], [], []
        for i in range(N):
            hw = min(m, N - 1 - i)
            if hw >= d:
                offs = np.arange(-hw, hw + 1)
            else:
                npts = {1: 3, 2: 4}[d]; offs = np.arange(-(npts - 1), 1)
            w = fd_weights(0.0, offs.astype(float), d)[d] / h ** d
            for o, wt in zip(offs, w):
                j = i + o
                if j < 0: R.append(i); C.append(0); V.append(wt * np.exp(l * j * h))
                else: R.append(i); C.append(j); V.append(wt)
        out.append(sp.csr_matrix((V, (R, C)), shape=(N, N)))
    return out
vw.BaseGrid.stencils = stencils
rows = vw.run(sys.argv[2], int(sys.argv[3]))
if 'csv' in vw.kw: rw.write_rows(rows, vw.kw['csv'], rw.RATE_HEAD)
