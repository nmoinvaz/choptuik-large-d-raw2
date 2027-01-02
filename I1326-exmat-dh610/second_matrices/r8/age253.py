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

P = np.asarray(F[c]) * rs[:, None] / rs[None, :]
km = np.r_[km0, km0]
ri = rs
sc = lambda M: M * rs[:, None] / ri[None, :]
Aff = Ae[:-1, :-1]
left = sc(np.asarray(F[c]))
ycol = np.zeros((G, N))
Sinf, Sl2, Smin = np.zeros(G), np.zeros(G), np.zeros(G)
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
    A_ = np.abs(K)
    y = A_.sum(0) * km
    ycol[b] = y[:N] + y[N:]
    linf = (A_ * km[None, :]).sum(1)
    l2 = np.zeros(n)
    for k in (0, 1):
        Kk = K[:, k * N:(k + 1) * N]
        l2 += np.sqrt(Kk[:, 0] ** 2 + 4 * (Kk[:, 1:] ** 2).sum(1))
    Sinf[b], Sl2[b], Smin[b] = linf.sum(), l2.sum(), np.minimum(linf, l2).sum()
np.savez(f"{R}/r8/age253.npz", ycol=ycol, Sinf=Sinf, Sl2=Sl2, Smin=Smin)
print("S by the l-infinity rows %.4e, by the l2 rows %.4e, per row min %.4e" % (Sinf.sum(), Sl2.sum(), Smin.sum()))
print("ratio l2 / linf %.3f, min / linf %.3f" % (Sl2.sum() / Sinf.sum(), Smin.sum() / Sinf.sum()))
dl = 6.64e-4
ages = c - np.arange(G)
tot = ycol.sum(0)
for lo, hi in ((100, 150), (300, 350), (500, 551)):
    js = slice(lo, hi)
    t = tot[js].sum()
    parts = {"b=0": ycol[0, js].sum(), "b>c": ycol[c + 1:, js].sum()}
    for a0, a1 in ((0, 1), (1, 10), (10, 30), (30, 100), (100, 254)):
        sel = (ages >= a0) & (ages < a1) & (np.arange(G) >= 1) & (np.arange(G) <= c)
        parts["a %d-%d" % (a0, a1 - 1)] = ycol[sel][:, js].sum()
    print("degrees %d-%d total %.4g:" % (lo, hi, t), {k: "%.1f%%" % (100 * v / t) for k, v in parts.items()})
jj = 525
for a in (0, 1, 2, 3, 5, 8, 12, 20, 40):
    print("age %d at j %d: y %.4g, ratio to age 0 %.3g, e^(-j d a) %.3g" % (a, jj, ycol[c - a, jj - 5:jj + 5].mean(), ycol[c - a, jj - 5:jj + 5].mean() / ycol[c, jj - 5:jj + 5].mean(), np.exp(-jj * dl * a)))
