"""the periods of the walk's refused roots against solution 11's stored walk11 points at the same D (scratch)"""
import glob, json, math, os, re
stored = {}
for l in open("C:/Users/nathan/Source/choptuik-large-d-raw2/I1326-s1011low-mm5/walk11/walk.jsonl", encoding="utf-8"):
    r = json.loads(l); stored[float(r["D"])] = float(r["Delta"])
for p in sorted(glob.glob("walk12/states/*.rejected"), key=os.path.getmtime):
    D, M, J = re.search(r"_D([0-9.]+)_M(\d+)_J(\d+)_", p).groups()
    d = 2 * math.pi / float(open(p).read().split()[3])
    s = stored.get(float(D))
    print(f"D {D} M {M} J {J}: refused root {d:.9f}" + (f", solution 11 stored {s:.9f}, difference {d - s:+.1e}" if s else ", no stored solution 11 at this D"))
import numpy as np
xs = {1 / (D - 2): d for D, d in stored.items()}
for p in sorted(glob.glob("walk12/states/*.rejected"), key=os.path.getmtime):
    D = float(re.search(r"_D([0-9.]+)_M", p)[1])
    if D in stored or D > 50: continue
    x = 1 / (D - 2); near = sorted(xs, key=lambda u: abs(u - x))[:5]
    v = sum(xs[u] * np.prod([(x - b) / (u - b) for b in near if b != u]) for u in near)
    d = 2 * math.pi / float(open(p).read().split()[3])
    print(f"D {D:g}: refused root {d:.9f}, solution 11 interpolated from five stored points {v:.9f}, difference {d - v:+.1e}")
