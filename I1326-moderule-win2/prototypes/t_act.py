import sys, csv
import numpy as np
sys.path.insert(0, 'D:/choptuik-moderule-out')
from t_wkb import mk, root, C_, action
k = int(sys.argv[1]) if __name__ == "__main__" else 3
w, th0, beta, us, c = mk(k)
def roots(lam):
    found = []
    for x in np.linspace(-12, 6, 13):
        for y in np.linspace(-8, 8, 11):
            t = root(c, lam, complex(x, y) * us, us)
            if t is None or abs(t.imag) < 1e-9 * us: continue
            if not any(abs(t - f) < 1e-6 * us for f in found): found.append(t)
    return sorted(found, key=abs)
for r in (csv.DictReader(open(sys.argv[2])) if __name__ == "__main__" else []):
    lam = complex(float(r["lam_re"]), float(r["lam_im"]))
    if lam.imag <= 0: continue
    f = roots(lam)
    t1, t2 = f[0], f[1]
    I0, I1, *_ = action(k, lam, t2, t1)
    print(f"lam {lam:.4f}  nu0 {I0/(2j*np.pi):.4f}  nu {(I0+I1)/(2j*np.pi):.4f}")
