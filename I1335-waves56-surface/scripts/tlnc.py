import sys, time, numpy as np
sys.argv = ["x"]; sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
import flow_polar as F
S = F.Slices.__new__(F.Slices)
S.M, S.W0 = F.metric("C:/Users/nathan/Source/out-waves56/tab/s4_4.5.npz"); S.X0, S.h = np.exp(S.W0), S.M.h
nf = F.NullFrame.__new__(F.NullFrame); nf.S = S; nf.h, nf.n = S.M.h, S.M.n
t = time.time(); nf.T = F.Tabled(S); print("table %.0f s" % (time.time() - t))
x = np.linspace(0.01, 0.99, 1024); v = nf.h * np.arange(1024) / 1024
t = time.time()
for _ in range(100): nf.T(v, x)
print("one evaluation %.2f ms" % ((time.time() - t) * 10))
n = 16; sg = nf.h * np.arange(n) / n
nf.mean = float(nf.lam_at(nf.h * np.arange(1024) / 1024).mean())
calls = [0]; T0 = nf.T
def T(v, X): calls[0] += 1; return T0(v, X)
nf.T = T
for nn in (16, 64):
    sg = nf.h * np.arange(nn) / nn; calls[0] = 0; t = time.time()
    c = nf.lnC(sg, 0 * sg)
    print("lnC on %d rays: %.0f s, %d evaluations, range %.4f..%.4f" % (nn, time.time() - t, calls[0], c.min(), c.max()))
