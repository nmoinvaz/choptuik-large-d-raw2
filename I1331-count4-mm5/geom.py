"""For ellipses about real rates: the nearest singularity to each boundary, and the known zeros less poles inside.

usage: geom.py STATE_PATH WORKTREE re,a,b ... [--zeros=x+yj,...]
"""
import sys
import numpy as np

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
sys.path.insert(0, pos[1] + "/solver/rt")
from rt_shoot_poles import poles

ps, D, mu = poles(pos[0])
known = [0j, complex(mu)] + [complex(v) for v in kw.get("zeros", "").split(",") if v]
P = [complex(re, im + s) for _, _, re, im in ps for s in (-1, 0, 1)]
P = sorted(set(P), key=lambda z: (z.real, z.imag))
# omega_2's poles count twice
mult = {p: sum(2 if n == "omega_2" else 1 for n, _, re, im in ps for s in (-1, 0, 1) if complex(re, im + s) == p) for p in P}
Z = []
for z in known:
    for w in (z, z.conjugate()):
        for s in (-1, 0, 1):
            if all(abs(w + 1j * s - v) > 1e-6 for v in Z):
                Z.append(w + 1j * s)
for spec in pos[2:]:
    c, a, b = (float(v) for v in spec.split(","))
    t = np.linspace(0, 2 * np.pi, 20001)
    edge = c + a * np.cos(t) + 1j * b * np.sin(t)
    inside = lambda z: ((z.real - c) / a) ** 2 + (z.imag / b) ** 2 < 1
    d, who = min([(float(np.abs(edge - w).min()), (k, w)) for k, L in (("pole", P), ("zero", Z)) for w in L], key=lambda x: x[0])
    nz, np_ = sum(map(inside, Z)), sum(mult[p] for p in P if inside(p))
    print(f"ellipse {c},{a},{b}: {c - a:.3f}..{c + a:.3f}; {nz} zeros - {np_} poles = {nz - np_}; nearest {who[0]} "
          f"{who[1].real:.3f}{who[1].imag:+.3f}i at {d:.3f}")
