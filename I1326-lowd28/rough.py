"""rough.py TARGET.npz STATE,STATE,...: Chebyshev coefficients on each piece of the stored state, of the prediction and of their difference, in quad-double, and where `clean` cuts at several levels"""
import sys, mpmath as mp, numpy as np
import log_chain as ch, log_colloc as lc
tgt, paths = sys.argv[1], sys.argv[2].split(","); q = np.load(tgt); mp.mp.dps = 75
s = ch.Pieces(str(q["D"]), int(q["M"]), str(q["degrees"]), str(q["uend"]), str(q["u0"]), str(q["bend"]), cut=str(q["cut"]), num=lc.qd); s.bends(q["gam"])
x = lc.QD(q["h"], q["l"], *q["rest"]) if "rest" in q else lc.quad(lc.DD(q["h"], q["l"])); print("target has all four parts:", "rest" in q, "| states:", ["rest" in np.load(p) for p in paths], flush=True)
gam = s.gam; v = lc.predict(s, paths); print("gam of the prediction against the stored one", np.abs(np.asarray(s.gam) - np.asarray(gam)).max(), flush=True)
def co(z, o, k): return np.abs((z[:s.nf].reshape(4 * s.K, s.N + 1)[:, o:o + k + 1] @ lc.qd(lc.cheb(k)[3]).T).h).max(0)
top = x[:s.nf].max()
for n, (o, k) in enumerate(s.parts_k()):
    a, b, c = co(x, o, k) / top, co(v, o, k) / top, co(v - x, o, k) / top; i = sorted({0, 4, *range(8, k + 1, max(1, k // 14)), k})
    print(f"piece {n}, degree {k}\n   coefficient " + " ".join(f"{j:8d}" for j in i)); [print(f"   {name:11s} " + " ".join(f"{z[j]:8.0e}" for j in i)) for name, z in (("stored", a), ("predicted", b), ("difference", c))]
    print("   last coefficient above 1e-14, -17, -20, -23, -26, -29:", [int(np.r_[0, np.nonzero(b > 10.0 ** -e)[0]].max()) for e in (14, 17, 20, 23, 26, 29)], "in the stored state", [int(np.r_[0, np.nonzero(a > 10.0 ** -e)[0]].max()) for e in (14, 17, 20, 23, 26, 29)], flush=True)
