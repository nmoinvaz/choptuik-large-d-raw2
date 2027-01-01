import sys, math, json
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Source/out-ringcount/scratch")
from fcont import *
Ds = ["3.7", "3.69", "3.66", "3.63", "3.6", "3.567", "3.533", "3.5"]
start = [(0.004559059919, 282.16), (0.004824, 338.07), (0.01969, 120.39), (0.020464, 113.43)]
hist = [[g] for g in start]
out = {}
for D in Ds:
    try:
        M = FR.Metric(MET + f"s5_{D}_G1.npz")
    except Exception as e:
        print(D, "no table", e); continue
    for i, h in enumerate(hist):
        g = h[-1]
        if len(h) >= 2:
            a, b = h[-2], h[-1]
            g = (b[0] * (b[0] / a[0]) ** 0.5, b[1] * (b[1] / a[1]) ** 0.5)
        r = None
        for seg in (16, 32):
            try:
                r = FR.newton(M, g, 0.0, seg=seg)
                if r["residual"] < 1e-8: break
            except Exception as e:
                r = None
        if r is None or r["residual"] > 1e-8:
            print(D, i, "FAILED from", g, flush=True); continue
        Phi, w, miss = rot_of(M, r)
        tr = float(np.trace(Phi))
        print(D, i, "X %.6g P %.5g turns %.5f trace %.5g ccw %.4f miss %.1e" % (r["X"], r["P"], r["turns"], tr, w, miss), flush=True)
        h.append((float(r["X"]), float(r["P"])))
        out[f"{D}_{i}"] = dict(D=float(D), X=float(r["X"]), P=float(r["P"]), turns=float(r["turns"]), trace=tr, wind=w, miss=miss)
json.dump(out, open("s5follow.json", "w"), indent=1)
