"""Solution 4's two rings followed down in D from the fold in small steps.  usage: s4track.py BGDIR OUT.csv"""
import sys

import numpy as np

sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_resonance as R  # noqa: E402

sol = R.Solution(4, argv[1])
Df = 3.927460
fold = np.array([0.16975, -0.25422])
rows = []
half = np.array([0.001944, -0.025018])          # the unstable ring at D 3.927 from the fold
for i, name in ((0, "partner"), (1, "stable side")):
    hist = [(0.0, fold)]
    D = 3.927
    step = 0.0005
    guess = fold + (half if i == 0 else -half)
    while D >= 3.88:
        t = np.sqrt(Df - D)
        if len(hist) > 2:
            (ta, za), (tb, zb) = hist[-2], hist[-1]
            guess = zb + (zb - za) * (t - tb) / (tb - ta)
        mu, G = sol.at(D)
        q = R.closed_ray(R.Field(mu, G), guess, tol=1e-11)
        ok = q is not None and np.abs(np.array([q["x"], q["y"]]) - guess).max() < 0.02 and np.abs(np.array([q["x"], q["y"]]) - hist[-1][1]).max() > 1e-5
        if not ok:
            step /= 2
            if step < 2e-5 or len(hist) < 2:
                print(f"{name}: lost below D {hist[-1][0] and Df - hist[-1][0] ** 2:.6f}", flush=True)
                break
            D = Df - hist[-1][0] ** 2 - step
            continue
        z = np.array([q["x"], q["y"]])
        hist.append((t, z))
        rows.append((name, D, q["x"], q["y"], q["turns"], q["tr"], q["rot"]))
        print(f"{name}: D {D:.6f} x {q['x']:.6f} y {q['y']:.6f} turns {q['turns']:.4f} trace {q['tr']:+.4f} rotation {q['rot']:.4f}", flush=True)
        step = min(step * 1.3, 0.003)
        if D - 3.9 > 1e-9 and D - step < 3.9:
            D = 3.9
        else:
            D -= step
with open(argv[2], "w", newline="\n") as h:
    h.write("side,D,x,y,turns,trace,rotation\n")
    for r in rows:
        h.write(f"{r[0]},{r[1]:.10g},{r[2]:.10g},{r[3]:.10g},{r[4]:.10g},{r[5]:.10g},{r[6]:.10g}\n")
