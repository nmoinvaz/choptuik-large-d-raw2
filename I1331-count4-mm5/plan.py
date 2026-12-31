"""Choose ellipses about real rates whose rectangles re 0..1, |im| <= 0.52 tile an interval, with the fewest points.

A point count is the one that keeps the phase step from the nearby singularities (poles and known zeros) under `rad`.
usage: plan.py STATE WORKTREE x0 x1 [--zeros=...] [--rad=1.0] [--n=LIST of ellipses re,a,b to size instead]
"""
import sys
import numpy as np

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
sys.path.insert(0, pos[1] + "/solver/rt")
from rt_shoot_poles import poles

ps, D, mu = poles(pos[0])
x0, x1 = float(pos[2]), float(pos[3])
rad = float(kw.get("rad", 1.0))
known = [0j, complex(mu)] + [complex(v) for v in kw.get("zeros", "").split(",") if v]
W = {}
for n, _, re, im in ps:
    for s in (-1, 0, 1):
        w = complex(re, im + s)
        W[w] = W.get(w, 0) + (2 if n == "omega_2" else 1)
Z = []
for z in known:
    for w in (z, z.conjugate()):
        for s in (-1, 0, 1):
            if all(abs(w + 1j * s - v) > 1e-6 for v in Z):
                Z.append(w + 1j * s)
pts = np.array(list(W) + Z)
m = np.array([float(v) for v in W.values()] + [1.0] * len(Z))
t = np.linspace(0, np.pi, 1501)


def need(c, a, b):
    edge = c + a * np.cos(t) + 1j * b * np.sin(t)
    d = np.abs(edge[:, None] - pts[None, :])
    load = np.where(d < 0.4, m / np.maximum(d, 1e-9), 0.0).sum(axis=1)
    speed = np.hypot(a * np.sin(t), b * np.cos(t))
    n = int(np.ceil((2 * np.pi * speed * load).max() / rad / 2) * 2)
    return max(n, 64), float(d.min())


def best(l, r):
    out = None
    for b in (0.62, 0.66, 0.7, 0.75, 0.8):
        a = (r - l) / 2 / np.sqrt(1 - (0.52 / b) ** 2)
        for shift in (-0.04, 0.0, 0.04):
            c = (l + r) / 2 + shift
            if c - a * np.sqrt(1 - (0.52 / b) ** 2) > l + 1e-9 or c + a * np.sqrt(1 - (0.52 / b) ** 2) < r - 1e-9:
                a2 = a + abs(shift) / np.sqrt(1 - (0.52 / b) ** 2)
            else:
                a2 = a
            if c - a2 < -mu + 0.05:
                continue
            n, d = need(c, a2, b)
            if out is None or n < out[0]:
                out = (n, round(c, 3), round(float(a2), 3), b, d)
    return out or (10 ** 9,)


step = 0.05
grid = [round(x0 + k * step, 3) for k in range(int(round((x1 - x0) / step)) + 1)]
cost, back = {0: 0}, {}
for j in range(1, len(grid)):
    for i in range(j):
        if i in cost and 0.3 <= grid[j] - grid[i] <= 1.45:
            e = best(grid[i], grid[j])
            if j not in cost or cost[i] + e[0] < cost[j]:
                cost[j], back[j] = cost[i] + e[0], (i, e)
j, out = len(grid) - 1, []
while j:
    i, e = back[j]
    out.append((grid[i], grid[j], e))
    j = i
for l, r, (n, c, a, b, d) in out[::-1]:
    print(f"covers {l}..{r}: ellipse {c} {a} {b} points {n} nearest {d:.3f}")
print(f"points {cost[len(grid) - 1]}, computed {cost[len(grid) - 1] // 2}")
