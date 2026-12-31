"""Closed rays of solution 4 on the full equations, from starts around the fold found by s4fold.py.  usage: s4closed.py BGDIR D..."""
import sys

import numpy as np

sys.path.insert(0, "D:/choptuik-ringswing/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_resonance as R  # noqa: E402

sol = R.Solution(4, argv[1])
for D in map(float, argv[2:]):
    mu, G = sol.at(D)
    fd = R.Field(mu, G)
    got = []
    for x in np.linspace(0.08, 0.30, 12):
        for y in np.linspace(-0.6, 0.1, 8):
            q = R.closed_ray(fd, (x, y), tol=1e-11)
            if q and all(abs(q["x"] - o["x"]) > 1e-5 or abs(q["y"] - o["y"]) > 1e-4 for o in got):
                got.append(q)
    print(f"D {D:g}: {len(got)} closed rays", flush=True)
    for q in sorted(got, key=lambda q: q["x"]):
        print(f"    x {q['x']:.6f} y {q['y']:.6f} turns {q['turns']:.4f} trace {q['tr']:+.5f} rotation {q['rot']:.4f} det {q['det']:.9f}", flush=True)
