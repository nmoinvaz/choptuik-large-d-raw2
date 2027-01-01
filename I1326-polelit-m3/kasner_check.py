"""Isotropic collapse -dt^2 + t^(2p) delta_ij with phi = q ln t, against R_mn = d_m phi d_n phi."""
import sys
import sympy as sp

mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
bad = []
for d in range(3, 9):
    D, n = d + 1, d - 1
    t = sp.symbols("t", positive=True)
    p, q = sp.Rational(1, d), sp.sqrt(sp.Rational(n, d))
    if mutate == "q":
        q = sp.sqrt(sp.Rational(d, n))
    x = [t, *sp.symbols(f"x1:{D}")]
    g = sp.diag(-1, *[t ** (2 * p)] * d)
    gi = g.inv()
    G = [[[sum(gi[a, e] * (g[e, b].diff(x[c]) + g[e, c].diff(x[b]) - g[b, c].diff(x[e]))
               for e in range(D)) / 2 for c in range(D)] for b in range(D)] for a in range(D)]
    for m in (0, 1):
        R = sum(sp.diff(G[a][m][m], x[a]) - sp.diff(G[a][m][a], x[m])
                + sum(G[a][a][e] * G[e][m][m] - G[a][m][e] * G[e][m][a] for e in range(D))
                for a in range(D))
        want = (q / t) ** 2 if m == 0 else 0
        if sp.simplify(R - want) != 0:
            bad.append((D, m))
    # this repository's field is phi / sqrt(2 n)
    rate = sp.sqrt(2) * q / sp.sqrt(2 * n)
    if sp.simplify(rate - 1 / sp.sqrt(D - 1)) != 0:
        bad.append((D, "rate"))
    print(f"D={D} p={p} q^2={q**2} sqrt2*dphi0/dlnt={sp.nsimplify(rate)}")
print("FAIL" if bad else "PASS", bad)
sys.exit(1 if bad else 0)
