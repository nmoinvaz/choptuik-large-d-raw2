import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
import mode_rule as R
for k in (6, 20):
    C = R.Closed(k); Cw = R.Closed(k, sheet=True)
    print(k, "c(0)", Cw.c(np.array(0j)), "c_w near -us", Cw.c(np.array(-C.us*0.999+0j)), "c", C.c(np.array(-C.us*0.999+0j)))
    lam = 1j * C.w
    ch = R.Chain(C, lam)
    found = []
    for r in (0.05, 0.3, 1.0, 3.0, 6.0, 8.0, 12.0, 20.0):
        for ang in np.linspace(0, 2 * np.pi, 13)[:-1]:
            try:
                t = Cw.newton(lam, -C.us + r * C.us * np.exp(1j * ang))
            except RuntimeError:
                continue
            if not any(abs(t - f) < 1e-6 * C.us for f in found):
                found.append(t)
    print(" principal t1 t2 /us", ch.t1 / C.us, ch.t2 / C.us, "wrong-sheet roots", [complex(np.round(f / C.us, 3)) for f in found])
for k in (6, 20):
    C = R.Closed(k)
    for sign in (-1, 1):
        Cw = R.Closed(k, sheet=True)
        def c(u, Cw=Cw, sign=sign):
            th = Cw.th1 + Cw.beta * np.asarray(u, complex)
            q = np.sqrt(1 - np.exp(-2 * th))
            return q * (1 / R.agm(np.ones_like(q), q) + sign * 2j / R.agm(np.ones_like(q), np.sqrt(np.exp(-2 * th)))) / Cw.norm
        Cw.c = c
        lam = 1j * C.w
        roots = []
        for x in np.linspace(-30, 30, 31):
            for y in np.linspace(-30, 30, 31):
                u = complex(x, y) * C.us
                try:
                    t = Cw.newton(lam, u)
                except (RuntimeError, ZeroDivisionError):
                    continue
                if not any(abs(t - f) < 1e-6 * C.us for f in roots):
                    roots.append(t)
        print(k, sign, len(roots), [complex(np.round(f / C.us, 2)) for f in roots][:8])
