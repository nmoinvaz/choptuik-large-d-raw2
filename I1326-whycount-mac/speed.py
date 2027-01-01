import sys, os
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326count/solver/newmath"))
import why_count as y
y.flint(900)
from flint import arb, acb
R = y.drift()
def sp(j, K):
    r = R[j].mid(); e = arb(1e-20); b, _ = y.background(None, r, K); b2, _ = y.background(None, r + e, K); q = r * r / 2
    v0, v1, v2 = y.miss(b, q, 0, K), y.miss(b, q, 1e-10, K), y.miss(b2, (r + e) ** 2 / 2, 0, K)
    return float((-(v2 - v0) / e / ((v1 - v0) / arb(1e-10 - 1e-12))).real / r)
for j in (0, 3, 10, 20):
    L = [(K, sp(j, K)) for K in (240, 480, 960)]; a, b, c = (v for _, v in L)
    print(j, float(R[j]), L, "1/K limits", 2 * b - a, 2 * c - b, flush=True)
