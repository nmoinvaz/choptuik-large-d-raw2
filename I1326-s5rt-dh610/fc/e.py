from rules import Jcurve
from data import *
for D in (9, 8, 7, 6.5, 6, 5.5, 5, 4.5, 4.25, 4):
    j = {s: Jcurve(s, D) for s in range(1, 6) if (s < 5 or D >= 6)}
    st = {s: j[s] - j[s - 1] for s in range(2, 6) if s in j}
    e = {s: st[s] - st[s - 1] for s in range(3, 6) if s in st}
    print(D, "steps", " ".join(f"{st[s]:.4f}" for s in st), "| e", " ".join(f"s{s} {e[s]:+.4f}" for s in e))
