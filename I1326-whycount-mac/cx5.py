import numpy as np, sys
from flint import ctx
ctx.prec = 400
from cxf import newton, back, weak
import cxf
from cxcount import count, V
for K in (160, 240, 320):
    a, om, J, d = newton(1.004, 6.0165, K); print(K, float(a), float(om), J, d, count(a, om, K, 0.01), count(a, om, K, 0.2), flush=True)
K=240; b = back(a, om, K)[0]
def root(nu):
    for _ in range(40):
        h = 1e-7; f = V(b, a, om, nu, K); g = (V(b, a, om, nu + h, K) - f) / h; s = f / g; s *= min(1, .1 / abs(s)); nu -= s
        if abs(s) < 1e-11: break
    return nu, abs(s)
for g in (0.3+1.2j, 0.7+2.4j, 1.2+3.5j, 1.7+4.6j, 2.2+5.6j, 0.1+7j,0.05+8j, .5+6.5j, 1+7j,2+8j, 3+7j): print(g, root(g))
