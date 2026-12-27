import sys, json, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
B = "D:/choptuik-1331control-out/step3b/s2"
x = np.arange(ns.N_X1 + 1) / ns.N_X1
for k in (1, 2, 3):
    R = {}
    for c in (4096, 8192):
        C, A = ns.load_run(np, f"{B}/ctrlpw_{c}.npz"), ns.load_run(np, f"{B}/m{k}_{c}.npz")
        v = ns.projected(np, ns.series(np, np.load(f"{B}/shape_m{k}.npz"), np.arange(ns.N_X + 1) / ns.N_X1), C["exact"][0])[:, :ns.N_X1 + 1]
        d = ns.fields(np, (A["samples"][8] - C["samples"][8])[:2]) / A["meta"]["eps"]
        W = ns.projected(np, np.where(np.isfinite(d), d, 0.0), C["exact"][8])[:, :ns.N_X1 + 1]
        F = np.sum(W * v) / np.sum(v * v)
        R[c] = (W - F * v) / np.linalg.norm(W)
        prof = np.sqrt(np.sum(R[c] ** 2, axis=0))
        print(f"m{k} {c}: residual over 0-.25 .25-.5 .5-.75 .75-.9 .9-1:",
              " ".join(f"{np.linalg.norm(R[c][:, (x >= a) & (x <= b)]):.1e}" for a, b in ((0, .25), (.25, .5), (.5, .75), (.75, .9), (.9, 1))),
              f" max at x = {x[int(np.argmax(prof))]:.3f}")
    print(f"m{k}: residual 8192 - 4096: {np.linalg.norm(R[8192] - R[4096]):.1e} of {np.linalg.norm(R[8192]):.1e}")
