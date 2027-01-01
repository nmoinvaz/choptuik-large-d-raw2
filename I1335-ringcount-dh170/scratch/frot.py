import sys, math
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import numpy as np
import flow_rings as FR
T = "/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/s4_3.8_G1.npz"
M = FR.Metric(T)
r = FR.newton(M, (0.09287648431, 46.92780373), 0.0, seg=16)
print(r)
seg, nseg = 48, 10
T_ = M.h / seg
cur = np.log(np.array([r["X"], r["P"]])); ln = np.zeros((seg, 2))
for j in range(seg):
    ln[j] = cur
    end, _ = FR.half(M, np.exp(cur)[:, None], j * T_, nseg, T=T_)
    cur = np.log(end[:, 0])
print("closure miss", cur - ln[0])
le, J, ang, lo, hi = FR.segments(M, ln, 0.0, seg, nseg)
Phi = np.eye(2)
v = np.array([1.0, 0.0]); wind = 0.0
for j in range(seg):
    Phi = J[j] @ Phi
    w = J[j] @ v; d = math.atan2(w[1], w[0]) - math.atan2(v[1], v[0]); d = (d + math.pi) % (2 * math.pi) - math.pi
    wind += d; v = w / np.linalg.norm(w)
print("trace", np.trace(Phi), "det", np.linalg.det(Phi), "ccw winding turns", wind / 2 / math.pi, "turns", ang.sum() / 2 / math.pi)
print(Phi)
