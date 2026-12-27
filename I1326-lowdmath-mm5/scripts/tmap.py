"""how many harmonics a stored state needs in phi, tan(theta - t0) = b tan(phi - t0), to fall below 1e-6 (and 1e-7) of the field's size, by piece; b = 1 is no map"""
import sys; sys.path.insert(0, "tool4"); import numpy as np, log_chain as ch, log_colloc as lc
for path in sys.argv[1:]:
    q = np.load(path); deg = str(q["degrees"]) if "degrees" in q else str(q["N"]); P = ch.Pieces if "+" in deg else lc.Log
    s = P(str(q["D"]), int(q["M"]), deg, str(q["uend"]), str(q["u0"]), str(q["bend"]), **({"cut": str(q["cut"])} if "cut" in q and "+" in deg else {})); y, z, l, w = (v.h for v in s.unpack(lc.DD(q["h"], q["l"]))); K = s.K; G = 4096; phi = 2 * np.pi * np.arange(G) / G
    u = s.u.h.ravel(); h = 2 * np.arange(K) + 1; ev = np.exp(s.C.h @ l)[:, None]                 # the cone on the lines
    pts = [int(np.abs(u - v).argmin()) for v in (0, 1e-3, 1e-2, 0.1, 1.0)]; print(f"D {s.D} M {s.M} period {s.period(lc.DD(q['h'], q['l'])):.3f}; columns U = 0, 1e-3, 1e-2, 0.1, 1 and the cone: harmonic where the fields fall below 1e-6 | 1e-7")
    lh = np.linalg.lstsq(np.array([[np.cos(2 * j * t) for j in range(s.L // 2 + 1)] + [np.sin(2 * j * t) for j in range(1, s.L // 2 + 1)] for t in 2 * np.pi * np.arange(s.G) / s.G / (2 if False else 1)]), np.log(ev[:, 0]), rcond=None)[0] if False else None
    for t0 in (0.5,):
        for b in (1, 0.8, 0.6, 0.5, 0.4, 0.3, 0.2):
            c = t0 * np.pi; th = c + np.arctan2(b * np.sin(phi - c), np.cos(phi - c)); out = []
            for tol in (1e-6, 1e-7):
                r = []
                for p in pts:
                    m = 0
                    for v in (y, z):
                        f = np.cos(np.outer(th, h)) @ v[0::2, p] + np.sin(np.outer(th, h)) @ v[1::2, p]; a = np.abs(np.fft.rfft(f)) / G * 2; a /= np.abs(v).max(); k = np.nonzero(a > tol)[0]; m = max(m, k[-1] if len(k) else 0)
                    r.append(m)
                out.append(" ".join(f"{m:4d}" for m in r))
            print(f"   t0 {t0} b {b:3}: " + " | ".join(out))
