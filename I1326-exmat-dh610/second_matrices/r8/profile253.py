import sys, numpy as np, json
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt")
import cone_matrix as cm
R = "/home/nathan/Source/out-exmat"
c, G, nc, k1 = 253, 280, 550, 400
tg = cm.tangent_class()(f"{R}/r1/orbit/orbit.npz", f"{R}/in/I1326-exist2/s2_n80_h3.npz", 0.22, nc)
N = tg.b.N
J, rs, km0 = cm.weights(N)
Us, Es, info = cm.load_groups(f"{R}/r1/groups", G)
import os
F, B = (np.load(f"{R}/r1/chain/{x}.npy", mmap_mode="r") for x in ("F", "B"))
vca, psia = cm.end_vectors(tg, N - 1, N)
idxa, Mall, _ = cm.bordered_matrix(np.asarray(F[G]), vca, psia, N - 1, N, rs, J)
vc, psi = cm.end_vectors(tg, k1, N)
idx, A, _ = cm.bordered_inverse(np.asarray(F[G]), vc, psi, k1, N, rs, J)
Ae = cm.extend_inverse(A, idx, 2 * N)
n = 2 * N
Rm = np.eye(n + 1) - Ae @ Mall
P = np.asarray(F[c]) * rs[:, None] / rs[None, :]
PR = np.abs(P @ Rm[:n, :])
defcol = PR[:, :n].sum(0) + PR[:, n]          # per input column, plus T column added
defrow = PR[:, :n].sum(1)
# table per input degree / per output degree
km = np.r_[km0, km0]
ri = rs
sc = lambda M: M * rs[:, None] / ri[None, :]
Aff = Ae[:-1, :-1]
left = sc(np.asarray(F[c]))
cin = np.zeros(n); rout = np.zeros(n)
Pm = None
for b in range(G - 1, -1, -1):
    if b == c: Pm = np.eye(n)
    elif b < c: Pm = Pm @ Us[b]
    if b:
        Mb = (J * rs)[:, None] * np.asarray(B[b]) / ri[None, :]
        K = left @ (Aff @ Mb)
    else:
        K = left @ Aff
    if 1 <= b <= c: K = K - sc(Pm)
    cin += np.abs(K).sum(0) * km
    rout += (np.abs(K) * km[None, :]).sum(1)
np.savez(f"{R}/r8/profile253.npz", cin=cin, rout=rout, defcol=defcol, defrow=defrow)
def fold(v): return v[:N] + v[N:2 * N]
for name, v in (("table by input degree", fold(cin)), ("table by output degree", fold(rout)), ("defect by input degree", fold(defcol)), ("defect by output degree", fold(defrow))):
    bands = [(0, 100), (100, 200), (200, 300), (300, 400), (400, 450), (450, 500), (500, 551)]
    print(name, "total %.4e" % v.sum(), ["%d-%d: %.3e" % (a, b, v[a:b].sum()) for a, b in bands])
