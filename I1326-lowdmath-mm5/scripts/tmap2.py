"""harmonics needed in phi, tan(theta - t0 pi) = b tan(phi - t0 pi): at the center for 1e-6, at U = 0.1 for 1e-8, at the cone for 1e-10, of the fields' size there"""
import sys; sys.path.insert(0, "tool4"); import numpy as np, log_chain as ch, log_colloc as lc
for path in sys.argv[1:]:
    q = np.load(path); deg = str(q["degrees"]) if "degrees" in q else str(q["N"]); P = ch.Pieces if "+" in deg else lc.Log
    s = P(str(q["D"]), int(q["M"]), deg, str(q["uend"]), str(q["u0"]), str(q["bend"]), **({"cut": str(q["cut"])} if "cut" in q and "+" in deg else {})); y, z, l, w = (v.h for v in s.unpack(lc.DD(q["h"], q["l"]))); K = s.K; G = 2048; phi = 2 * np.pi * np.arange(G) / G
    u = s.u.h.ravel(); h = 2 * np.arange(K) + 1; pts = [(int(np.abs(u - v).argmin()), t) for v, t in ((0, 1e-6), (1e-2, 1e-6), (0.1, 1e-8), (0.5, 1e-9), (1.0, 1e-10))]; res = []
    for t0 in np.arange(0, 1, 0.1):
        for b in (1, 0.85, 0.7, 0.6, 0.5):
            if b == 1 and t0: continue
            c = t0 * np.pi; th = c + np.arctan2(b * np.sin(phi - c), np.cos(phi - c)); r = []; Cc, Ss = np.cos(np.outer(th, h)), np.sin(np.outer(th, h))
            for p, tol in pts:
                m = 0
                for v in (y, z): a = np.abs(np.fft.rfft(Cc @ v[0::2, p] - Ss @ v[1::2, p])) / G * 2; a /= np.abs(v[:, p]).max(); k = np.nonzero(a > tol)[0]; m = max(m, k[-1])
                r.append(m)
            res.append((max(r), t0, b, r))
    print(f"D {s.D} M {s.M}: U = 0 (1e-6), 1e-2 (1e-6), 0.1 (1e-8), 0.5 (1e-9), 1 (1e-10)"); print("  no map", res[0][3])
    for m, t0, b, r in sorted(res[1:], key=lambda v: (v[3][-1], v[0]))[:6]: print(f"  least at the cone: t0 {t0:.1f} b {b}", r)
    for m, t0, b, r in sorted(res[1:])[:4]: print(f"  least maximum:     t0 {t0:.1f} b {b}", r)
