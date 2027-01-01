import numpy as np, sys
from flint import acb, arb
import cxf
from cxf import back, weak, scale, expo, newton
def M(a, om, nu, K):
    b = back(a, om, K)[0]; return complex(weak(b, nu, K) / scale(K, expo(a, om) + acb(nu)))
def onaxis(a, y, om, K):
    """strength a and y with a zero at nu = i y, at the frequency om"""
    for _ in range(25):
        h = 1e-7; f, fa, fy = M(a, om, 1j * y, K), M(a + h, om, 1j * y, K), M(a, om, 1j * (y + h), K)
        fa, fy = (fa - f) / h, (fy - f) / h; d = np.linalg.solve([[fa.real, fy.real], [fa.imag, fy.imag]], [-f.real, -f.imag])
        d *= min(1, 0.05 / np.abs(d).max()); a, y = a + d[0], y + d[1]
        if np.abs(d).max() < 1e-8: return a, y
    return None
if __name__ == "__main__":
    K = 100
    for m, (a0, w0) in enumerate(((0.709805376, 3.978969507), (0.839607073, 4.512481007), (0.906924202, 4.957568549), (0.950064965, 5.346576611), (0.980796251, 5.696280408))):
        for s in (-1, 1):
            a, y, om = a0, w0, w0
            for i in range(1, 15):
                om = w0 + s * 0.1 * i; r = onaxis(a, y, om, K)
                if r is None: print(m, "lost at", om); break
                a, y = r
                if i % 3 == 0: print(m, "omega %.3f a %.5f y %.5f y/omega %.4f a*om %.4f" % (om, a, y, y / om, a * om), flush=True)
