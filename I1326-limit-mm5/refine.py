#!/usr/bin/env python3
"""refine.py OUT SOL STATE:M:J ...: re-solve stored states of the walk at the same D with other M and J, and print the change of Delta."""
import math, os, re, sys
import low_dx as W
out, sol = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
for job in sys.argv[3:]:
    p, M, J = job.rsplit(":", 2); s = W.load(p); D = re.search(r"_D([0-9.]+|inf)_M", p)[1]; t = W.solve(out, sol, W.x_of(D), W.shape(s, int(M), int(J), s["a"]))
    if t is not None: a, b = (2 * math.pi / v["w"] for v in (s, t)); print(f"refined {sol} D {D}: M {s['M']} J {s['J']} {a:.12f} -> M {M} J {J} {b:.12f}, change {b - a:+.2e}", flush=True)
