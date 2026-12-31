import sys, csv
import numpy as np
sys.path.insert(0, 'D:/choptuik-moderule-out')
from t_wkb import mk, root, C_
k = int(sys.argv[1])
w, th0, beta, us, c = mk(k)
for r in csv.DictReader(open(sys.argv[2])):
    lam = complex(float(r["lam_re"]), float(r["lam_im"]))
    if lam.imag <= 0: continue
    found = []
    for x in np.linspace(-12, 6, 19):
        for y in np.linspace(-8, 8, 17):
            t = root(c, lam, complex(x, y) * us, us)
            if t is None: continue
            if t.real < -us and abs(t.imag) < 1e-9 * us: continue
            if not any(abs(t - f) < 1e-6 * us for f in found): found.append(t)
    print(f"lam {lam:.4f} |Lam|={abs(lam)*us:.4f}", " ".join(f"({(f/us).real:.3f},{(f/us).imag:.3f})" for f in sorted(found, key=abs)[:6]))
