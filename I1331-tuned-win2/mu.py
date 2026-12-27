import sys, json, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt
from decimal import Decimal
d = np.load(sys.argv[1]); info = json.loads(str(d["meta"])); r = nt.grid(1.0, 1.0 / info["K"])
en = nt.Engine(r, d["s"].copy(), Decimal(10))
th = tl = 0.0
def show(t):
    mu = en.mu
    i = [int(np.searchsorted(r, v)) for v in (0.05, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4)]
    print("t %.3f  mu max %.3f at r %.3f | " % (t, mu.max(), r[int(mu.argmax())]) + " ".join("%.3f" % mu[j] for j in i))
    print("       |X,Pt|  " + " ".join("%.2f" % np.hypot(en.s[2, j], en.s[4, j]) for j in i))
show(0.0)
nxt = 0.05
while th < 0.49:
    th, tl, rows, status = en.advance(th, tl)
    if th > nxt:
        show(th); nxt += 0.05
    if status in (1, 3) or en.mu.max() > 0.5: show(th); break
