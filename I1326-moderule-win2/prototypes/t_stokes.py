import sys, time
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
import mode_rule as R
import flint
from flint import acb, arb
flint.ctx.prec = 600
# constant c: S = 2^(lam-1)/(sqrt(pi) Gamma(lam))
c = [arb(1)] + [arb(0)] * 400
for lam in [acb("0.7", "3.1"), acb("-2.3", "0.4")]:
    S, err = R.stokes(lam, c, 200)
    ex = acb(2) ** (lam - 1) * lam.rgamma() / arb.pi().sqrt()
    print("const lam", lam.str(5), "S", S.str(12), "exact", ex.str(12), "rel", float(abs(S / ex - 1).mid()), "err term", err)
    S2, err2, x, d = R.stokes(lam, c, 100, 10, tail=True)
    a, b = lam / 2, (lam + 1) / 2
    print(" d1 ours", d[1].str(8), "expected", (-2 * (1 - a) * (1 - b)).str(8))
# closed form c, check exactness S(0)=0 and convergence in N
for k in (3,):
    t = time.time()
    c = R.c_series(k, 600)
    w, th0, beta, us = R.lead_params(k)
    print("k", k, "u_s", float(us.mid()), "c1", float(c[1].mid()), "c series time", time.time() - t, "radius bits of c600", c[600].rad() / abs(c[600].mid()))
    G = lambda u: None
    u = us / 3
    val = sum((c[j] * u ** j for j in range(601)), arb(0))
    m = acb(-2 * (th0 + beta * u)).exp(); g = (4 / (arb.pi() ** 2) * (1 - m) * m.elliptic_k() ** 2).real
    m0 = acb(-2 * th0).exp(); g0 = (4 / (arb.pi() ** 2) * (1 - m0) * m0.elliptic_k() ** 2).real
    print(" series c at u_s/3:", val.str(20), " closed form:", (g / g0).sqrt().str(20))
    for N in (200, 400, 600):
        t = time.time()
        for lam in [acb("2.0", "8.0"), acb(0)]:
            S, err = R.stokes(lam, c, N)
            print(" N", N, "lam", lam.str(4), "S", S.str(15), "err", err, f"{time.time() - t:.1f}s")
