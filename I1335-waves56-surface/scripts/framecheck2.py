import sys, numpy as np
sys.argv = ["x"]; sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
import waves_higher as W, flow_polar as F
D = "4.5"
f = W.Fields("C:/Users/nathan/Source/out-waves4/st/s4_D%s.rts" % D)
mu = f.mu
nf = F.NullFrame("C:/Users/nathan/Source/out-waves56/tab/s4_%s.npz" % D, 256, [0.001, 0.02, 0.1, 0.25, 0.45])
print("period flow %.9f state %.9f" % (nf.period, 2 * np.pi * mu))
T = nf.period * np.arange(256) / 256
for xi in (0.001, 0.02, 0.1, 0.25, 0.45):
    mine = nf.at([xi])[0]
    rho = f.at(T / mu, xi)[0] / mu
    miss = [np.abs(np.roll(mine, k) - rho).max() for k in range(256)]
    k = int(np.argmin(miss))
    print("xi %.3f: state rho/mu %.5f..%.5f mine %.5f..%.5f, best miss over shifts %.1e at k %d" % (xi, rho.min(), rho.max(), mine.min(), mine.max(), miss[k], k))
