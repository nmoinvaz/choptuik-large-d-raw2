import numpy as np, sys, json
from cxcurve import M
SOL = ((0.709805376, 3.978969507), (0.839607073, 4.512481007), (0.906924202, 4.957568549), (0.950064965, 5.346576611), (0.980796251, 5.696280408), (1.004139309, 6.016550669))
def onaxis(a, om, t, K):
    """(a, omega) with a weak zero at nu = i t omega"""
    for _ in range(25):
        h = 1e-7; f, fa, fo = M(a, om, 1j * t * om, K), M(a + h, om, 1j * t * om, K), M(a, om + h, 1j * t * (om + h), K)
        fa, fo = (fa - f) / h, (fo - f) / h; d = np.linalg.solve([[fa.real, fo.real], [fa.imag, fo.imag]], [-f.real, -f.imag])
        d *= min(1, 0.04 / np.abs(d).max()); a, om = a + d[0], om + d[1]
        if np.abs(d).max() < 1e-8: return a, om
    return None
if __name__ == "__main__":
    K, out = 120, {}
    for m, (a0, w0) in enumerate(SOL[:5]):
        L = [(1.0, a0, w0)]
        for s in (-1, 1):
            a, om = a0, w0
            for i in range(1, 26):
                t = 1 + s * 0.02 * i; r = onaxis(a, om, t, K)
                if r is None: print(m, "lost at", t); break
                a, om = r; L.append((t, a, om))
        out[m] = sorted(L); print(m, [(round(t, 2), round(a, 4), round(o, 4)) for t, a, o in out[m][::5]], flush=True)
    json.dump(out, open("curves.json", "w"))
