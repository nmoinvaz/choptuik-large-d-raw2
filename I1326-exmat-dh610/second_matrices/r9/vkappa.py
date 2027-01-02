"""kappa and S_transport from vchain.npy (composite transport weights) and the r_up values of vrup logs.
usage: vkappa.py vchain.npy rup.log [rup2.log ...] [--mutate=shrink]"""
import sys, re, numpy as np
res = np.load(sys.argv[1])
logs = [a for a in sys.argv[2:] if not a.startswith("--")]
mut = "--mutate=shrink" in sys.argv
PAT = r"r_tail\(551..\) ([0-9.e+-]+)" if "--tail" in sys.argv else r"r_up\(l2\) ([0-9.e+-]+)"
rup = [float(m.group(1)) for f in logs for m in re.finditer(PAT, open(f).read())]
rmax = max(rup)
G, A1, _ = res.shape
tau = 1.3044723718250877 / 280
EM, nb = 0.215 + 6.637e-4, 551
sa, sb = None, None
# ellipse of the basis: foci -1/4 and 21/20 (s interval); only the centre and half-width matter
sa, sb = -0.25, 1.05
sc, h = (sa + sb) / 2, (sb - sa) / 2
th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
s = sc + h * np.cosh(EM + 1j * th)
def eta_of(z):
    x = (z - sc) / h
    return np.log(np.abs(x + np.sqrt(x + 1) * np.sqrt(x - 1)))
Lam = 3.8280350958229072
A = A1 - 1
eta_a = np.array([0] + [eta_of(1 - (1 - s) * np.exp(-a * tau)).max() for a in range(1, A + 1)])
D = EM - eta_a
cb = np.zeros(A + 1)
cb[1:] = np.exp(-nb * D[1:]) / np.sqrt(1 - np.exp(-2 * D[1:]))
cap = np.minimum(1 + Lam, cb)
if mut:
    cap = cap * 0.01
Wa = res[:, :, 1]
Ga = Wa * cap[None, :]
# ages whose start leaves fewer than A groups are cut by the end of the flow: the sums below use the available ages
kappa = np.array([rmax * Ga[g, 1:min(A, G - g) + 1].sum() for g in range(G)])
print(("r_tail(551..)" if "--tail" in sys.argv else "r_up(l2, degrees 300..550)") + f" over {len(rup)} groups: max {rmax:.3e}, min {min(rup):.3e}")
print("a:    " + " ".join(f"{a:7d}" for a in (1, 2, 3, 5, 8, 10, 15, 20, 30, 50)))
print("Delta " + " ".join(f"{D[a]:.1e}" for a in (1, 2, 3, 5, 8, 10, 15, 20, 30, 50)))
print("cb_a  " + " ".join(f"{cb[a]:7.3g}" for a in (1, 2, 3, 5, 8, 10, 15, 20, 30, 50)))
g0 = int(np.argmax(Wa[:, 30]))
print("W_a   " + " ".join(f"{Wa[g0, a]:7.4f}" for a in (1, 2, 3, 5, 8, 10, 15, 20, 30, 50)) + f"   (worst start group for a = 30: {g0})")
print("G_a   " + " ".join(f"{Ga[g0, a]:7.4f}" for a in (1, 2, 3, 5, 8, 10, 15, 20, 30, 50)))
print(f"1 + Lambda_550 = {1 + Lam:.4f}")
sumG = Ga[:, 1:].sum(1)
print(f"sum_a G_a: max over start groups {sumG.max():.3f} (group {int(np.argmax(sumG))}); kappa = r_up,max x sum: max {kappa.max():.4f}")
St = 2 * 27.54 * sumG.max()
print(f"S_transport = 2 x 27.54 x sum G_a = {St:.3e}")
meas = {1: 0.7691, 2: 0.5921, 5: 0.2714, 10: 0.07521, 20: 0.006132, 30: 6.375e-4}
cb3 = np.zeros(A + 1); cb3[1:] = np.exp(-300 * D[1:]) / np.sqrt(1 - np.exp(-2 * D[1:]))
G3 = Wa * np.minimum(1 + Lam, cb3)[None, :] * (0.01 if mut else 1.0)
bad = [a for a, m in meas.items() if G3[:, a].max() < m]
print("G_a with n = 300 (the degrees of the growth test) above the measured growth g_a (lower bounds) at a =", sorted(meas), ":", not bad)
sys.exit(1 if bad else 0)
