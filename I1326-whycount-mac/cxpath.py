import numpy as np, sys
from cxf import back, expo
from cxcount import wind
from cxcurve2 import SOL
K = 130
def count(a, om, x0=0.0):
    b = back(a, om, K)[0]; h = (a * om) ** 2 / 2; x1, y = h / 2 + 4, 3 * om + 8
    return wind(b, a, om, [x0 - 1j * y, x1 - 1j * y, x1 + 1j * y, x0 + 1j * y], K, 40, 0.8)[0]
P = [(0.3, 2.0), (0.5, 3.0)] + list(SOL)
print("start", P[0], count(*P[0]))
for m, (p, q) in enumerate(zip(P, P[1:])):
    print("between", m - 2, "and", m - 1, [round(count(p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])), 3) for s in (.02, 0.1, 0.3, 0.5, 0.7, 0.9, .98)], flush=True)
