# the two symmetry passes start from fitted shapes: each shape's distance from the exact direction over x <= 1
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
W = "D:/choptuik-large-d-raw2/I1331-step3-win2"
for sub, ctrl in (("s1", "D:/choptuik-large-d-raw2/I1331-control-win2"), ("s2", f"{W}/s2"), ("s2m21", f"{W}/s2m21"), ("s2g", f"{W}/s2g")):
    C = ns.load_run(np, f"{ctrl}/ctrlpw_4096.npz")
    x = np.arange(ns.N_X + 1) / ns.N_X1
    J = ns.N_X1 + 1
    for name, g in ns.gauge_dirs(np, C).items():
        g = g / np.abs(g[:, :J]).max()
        v = ns.series(np, np.load(f"{W}/{sub}/gauge_{name}.npz"), x)
        print(sub, name, f"fit off {np.abs(v[:, :J] - g[:, :J]).max():.2e}")
