from cxfull import *
K = 90
for m in (0, 1, 2):
    a, w, o = y.toy_solution(*y.GUESS[m], K); B = back(a, w, K); known = [0, 1, 2]; found = []
    f = lambda z: full(B, a, w, z, K)
    seeds = [complex(x, v) for v in np.arange(0, 2.2 * float(w) + 1, 0.9) for x in (0.4, 1.3, 2.3, 3.2, 4.2)]
    for s in seeds:
        z = s
        for _ in range(40):
            defl = lambda v: 1 / np.prod([v - t for t in known + found] or [1])
            h = 1e-7; F, Fh = complex(f(z)), complex(f(z + h)); dl = (Fh - F) / h / F - sum(1 / (z - t) for t in known + found)
            st = 1 / dl; st *= min(1, 0.4 / abs(st)); z -= st
            if abs(st) < 1e-9 or z.real < -1 or abs(z.imag) > 30: break
        if abs(st) < 1e-9 and z.real > 0.03 and abs(z.imag) < 3 * float(w) + 6:
            z = complex(round(z.real, 7), round(z.imag, 7) if abs(z.imag) > 1e-6 else 0.0)
            if all(abs(z - t) > 1e-5 for t in found + known): found.append(z); 
            if z.imag and all(abs(z.conjugate() - t) > 1e-5 for t in found): found.append(z.conjugate())
        if len(found) >= 4 * m + 2: break
    print(m, f"w {float(w):.4f}", len(found), sorted({(t.real, abs(t.imag)) for t in found}), flush=True)
