import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326count/solver/newmath"))
import why_count as y
y.flint(900)
from flint import arb, acb
for m in (0, 1, 2, 3):
    a, w, o = y.toy_solution(*y.GUESS[m], 200); L = []
    for K in (240, 480, 960):
        e = arb(1e-20); M = lambda a, w, nu: y.miss(y.background(a, acb(0, w), K)[0], (a * w) ** 2 / 2, nu, K)
        iw = acb(0, w); v = M(a, w, iw); vn = (M(a, w, iw + acb(1e-10)) - v) / 1e-10; va = (M(a + e, w, iw) - v) / e; vw = (M(a, w + e, iw) - v) / e
        L.append((complex(-va / vn), complex(-vw / vn)))
    R = [(8 * L[2][i] - 6 * L[1][i] + L[0][i]) / 3 for i in (0, 1)]; A, W = float(a), float(w)
    print(m, "dnu/da", R[0], "over a w^2:", R[0] / (A * W * W), " dnu/dw", R[1], "over a^2 w:", R[1] / (A * A * W), flush=True)
