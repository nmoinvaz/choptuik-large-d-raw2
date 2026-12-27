import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
B = "D:/choptuik-1331control-out/step3b/s2"
x = np.arange(ns.N_X + 1) / ns.N_X1
C = ns.load_run(np, f"{B}/ctrlpw_4096.npz")
for k in (1, 2):
    a, b = [ns.projected(np, ns.series(np, np.load(f"{B}/shape_m{k}{s}.npz"), x), C["exact"][0])[:, :ns.N_X1 + 1] for s in ("", "_M32")]
    F = np.sum(a * b) / np.sum(b * b)
    print(f"m{k}: shape of M 48 less M 32 (best multiple), projected, relative: {np.linalg.norm(a - F * b) / np.linalg.norm(a):.2e}")
