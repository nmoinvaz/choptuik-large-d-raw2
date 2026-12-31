import sys, csv
import numpy as np
sys.path.insert(0, 'D:/choptuik-moderule-out')
from t_wkb import mk, root, action
import t_act
def nu(k, lam, seeds=None):
    w, th0, beta, us, c = mk(k)
    found = []
    for x in np.linspace(-12, 6, 13):
        for y in np.linspace(-8, 8, 11):
            t = root(c, lam, complex(x, y) * us, us)
            if t is None or abs(t.imag) < 1e-9 * us: continue
            if not any(abs(t - f) < 1e-6 * us for f in found): found.append(t)
    f = sorted(found, key=abs)
    I0, I1, *_ = action(k, lam, f[1], f[0])
    return I0 / (2j * np.pi), f, w, us
if __name__ == "__main__":
    for k in (2, 3, 4, 5, 8, 12, 16, 20, 30, 50):
        try:
            v, f, w, us = nu(k, 1j * float(mk(k)[0]))
        except Exception as e:
            print(k, "fail", e); continue
        print(f"k {k} omega {w:.4f} nu(i omega) {v:.4f}  -nu-k {(-v.real - k):.4f}  turning/us {f[0]/us:.3f} {f[1]/us:.3f}")
