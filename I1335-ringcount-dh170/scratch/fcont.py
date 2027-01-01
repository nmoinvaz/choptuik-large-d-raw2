import sys, math, os
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import numpy as np
import flow_rings as FR
MET = "/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/"

def rot_of(M, r, seg=48, nseg=10):
    T_ = M.h / seg
    cur = np.log(np.array([r["X"], r["P"]])); ln = np.zeros((seg, 2))
    for j in range(seg):
        ln[j] = cur
        end, _ = FR.half(M, np.exp(cur)[:, None], j * T_, nseg, T=T_)
        cur = np.log(end[:, 0])
    le, J, ang, lo, hi = FR.segments(M, ln, 0.0, seg, nseg)
    Phi = np.eye(2); v = np.array([1.0, 0.0]); wind = 0.0
    for j in range(seg):
        Phi = J[j] @ Phi
        w = J[j] @ v; d = math.atan2(w[1], w[0]) - math.atan2(v[1], v[0]); d = (d + math.pi) % (2 * math.pi) - math.pi
        wind += d; v = w / np.linalg.norm(w)
    return Phi, wind / 2 / math.pi, float(np.abs(cur - ln[0]).max())

if __name__ == "__main__":
    for D, guess in (("3.7", [(0.004559059919, 282.16), (0.004824, 338.07), (0.01969, 120.39), (0.020464, 113.43)]),):
        M = FR.Metric(MET + f"s5_{D}_G1.npz")
        for g in guess:
            r = FR.newton(M, g, 0.0, seg=16)
            Phi, w, miss = rot_of(M, r)
            print(D, g, "turns %.5f trace %.4f" % (r["turns"], r["trace"]), "Phi trace %.4f" % np.trace(Phi), "ccw wind %.5f" % w, "M10 %.3f" % Phi[1, 0], "miss %.1e" % miss)
