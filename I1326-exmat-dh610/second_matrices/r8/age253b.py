import sys, numpy as np, json
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt")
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
Pm = None
Aff = Ae[:-1, :-1]
import cone_rows as cr
dl = 6.637e-4
kmA = np.r_[cr.class_weights(N, 0.215, 0.215)] ; kmM = cr.class_weights(N, 0.215, 0.215 + dl)
print("km check", np.abs(kmA - km0).max())
names = ["inf_star", "l2_star", "inf_m", "l2_m"]
Sres = {k: np.zeros(G) for k in names}
ycol_m = np.zeros((G, N))
tailout = {}
for b in range(G - 1, -1, -1):
    if b == c: Pm = np.eye(n)
    elif b < c: Pm = Pm @ Us[b]
    if b:
        Mb = (J * rs)[:, None] * np.asarray(B[b]) / ri[None, :]
        K = left @ (Aff @ Mb)
    else:
        K = left @ Aff
    if 1 <= b <= c: K = K - sc(Pm)
    i1, l1 = cr.rows(K, kmA)
    i2, l2 = cr.rows(K, kmM)
    Sres["inf_star"][b], Sres["l2_star"][b], Sres["inf_m"][b], Sres["l2_m"][b] = i1.sum(), l1.sum(), i2.sum(), l2.sum()
    y = np.abs(K).sum(0) * np.r_[kmM, kmM]
    ycol_m[b] = y[:N] + y[N:]
for k in names: Sres[k] = Sres[k]
tot = {k: v.sum() for k, v in Sres.items()}
print("block", c, {k: "%.4e" % v for k, v in tot.items()})
print("ratios to inf_star:", {k: "%.3f" % (v / tot["inf_star"]) for k, v in tot.items()})
S_rows_min = None
print("l2 with class eta_m below inf_star by %.3f" % (tot["l2_m"] / tot["inf_star"]))
# tail beyond n_c, class eta_m
jj = np.arange(N, 4000)
kt = (1 + np.exp(-2 * 0.215 * jj)) * np.exp(-jj * dl)
print("output tail at age 0 (K = -I, two components), j in [%d, 4000): %.4g" % (N, 2 * kt.sum()))
tab = ycol_m.sum(0)
j0 = np.arange(400, N)
fit = np.polyfit(np.log(j0), np.log(tab[400:N] / np.exp(-j0 * dl)), 1)
print("y_j (class eta*) power law fit over 400..550: exponent %.3f, value at 550 %.4g" % (fit[0], np.exp(np.polyval(fit, np.log(N - 1)))))
ext = np.exp(np.polyval(fit, np.log(jj))) * np.exp(-jj * dl)
print("input part above n_c (class eta_m, extrapolated, power law): %.4g" % ext.sum())
np.savez("/home/nathan/Source/out-exmat/r8/age253b.npz", **Sres, ycol_m=ycol_m)
