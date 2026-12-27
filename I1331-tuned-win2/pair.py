import sys, json, numpy as np
D = sys.argv[1]
b = json.load(open(D + "/bisect.json"))
for side in ("lo", "hi"):
    d = np.load(f"{D}/run_{b[side]!r}.npz")
    m = json.loads(str(d["meta"]))
    print(side, {k: m[k] for k in ("p", "outcome", "t_end", "steps", "regrids", "cells_end", "smin", "max_mu", "max_mu_at",
                                   "end_mu", "end_mu_at", "zeros", "end")})
    print("  zeros", " ".join(f"{z:.6f}" for z in d["zeros"]))
    h = d["hist"]
    for q in list(range(0, len(h), max(1, len(h) // 12))) + list(range(len(h) - 6, len(h))):
        t, M, mu, rmu, end, s, peak = h[q]
        print(f"   t {t:.7f} M/peak {M/peak:.3f} mu {mu:.3f} at {rmu:.4f} = {rmu/end:.2f} end; end {end:.4f} s {s:.2e}")
