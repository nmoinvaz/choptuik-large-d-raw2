import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
for f in sys.argv[1:]:
    s = ns.SeriesProfile(f, None, 128)
    tp = np.pi * np.arange(2000) / 2000
    p1 = s.center(tp)[0]
    full = np.r_[p1, -p1]
    z = int(np.sum(np.sign(full[1:]) != np.sign(full[:-1])) + (np.sign(full[0]) != np.sign(full[-1])))
    x = np.linspace(0, 1, 101)
    F = s(x, range(128))
    F = sum(F)
    print(f, "Delta %.10f" % s.delta, "zeros of p1 per period", z, "max |p1|", float(np.abs(p1).max()),
          "max |p|,|m| on x<=1", float(np.abs(F[:, :2]).max()), "p shape", F.shape)
