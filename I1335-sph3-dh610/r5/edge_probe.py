import sys, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sph3b/solver/newmath")
bgp, dxi = sys.argv[1], sys.argv[2]
sys.argv = ["vector_waves.py", "rates", bgp, "2", "--type=test", "--nochecks"]
import vector_waves as vw, ring_waves as rw
bg = rw.Bg(bgp)
out, g, Q = rw.rates(bg, 2, 0.01, float(dxi), 6, 0.8, 16, 60, 1e-5, 1, False, None, 4, 5.0)
for r in out[:1]:
    v = r["vec"]; W = np.abs(v[:g.N]) * g.x ** (g.n / 2); W /= W.max(); x = g.x
    e = W ** 2; tot = e.sum()
    print(f"dxi {dxi} rate {r['re']:+.5f} N {g.N}")
    for k in (5, 10, 20): print(f"  last {k} nodes (x >= {x[-k]:.3f}): {e[-k:].sum() / tot:.3f} of sum |W|^2 x^n")
    Wr = v[:g.N].real; d2 = np.abs(np.diff(Wr, 2)); sc = np.abs(Wr).max()
    print(f"  node-scale content: max |second difference| / max |W| = {d2.max() / sc:.3f} at x = {x[1:-1][np.argmax(d2)]:.3f}")
    print("  W x^(n/2) at the last 8 nodes:", " ".join(f"{w:.3f}" for w in W[-8:]))
