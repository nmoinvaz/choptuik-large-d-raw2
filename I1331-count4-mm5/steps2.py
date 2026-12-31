"""locate.py for a ring log with points added where its phase turns too fast: the points need not be equally spaced.

usage: locate2.py LOG STATE WORKTREE c,a,b [--extra=LOG,...] [--zeros=x+yj,...] [--drop=x+yj]
The phase is unwrapped over all points in order of angle, a periodic spline gives d log det, and its moments less those of
the known zeros plus those of the poles belong to the unknown zeros. Exit 1 when any is unknown.
"""
import re
import sys

import numpy as np
from scipy.interpolate import CubicSpline

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
sys.path.insert(0, pos[2] + "/solver/rt")
from rt_shoot_poles import poles

c, a, b = (float(v) for v in pos[3].split(","))
AT = re.compile(r"^  at (\S+) (\S+)i ln\|det\| (\S+) arg (\S+)$", re.M)
read = lambda path: np.array([[float(x) for x in m] for m in AT.findall(open(path).read())])
v = np.vstack([read(p) for p in [pos[0], *[q for q in kw.get("extra", "").split(",") if q]]])
v = v[v[:, 1] > 0]
th = np.arctan2(v[:, 1] / b, (v[:, 0] - c) / a)
assert np.abs(v[:, 0] + 1j * v[:, 1] - (c + a * np.cos(th) + 1j * b * np.sin(th))).max() < 1e-9, "a point is off the ellipse"
o = np.argsort(th)
th, v = th[o], v[o]
assert np.diff(th).min() > 1e-9, "a point twice"
th = np.concatenate([-th[::-1], th])
ln = np.concatenate([v[::-1, 2], v[:, 2]])
arg = np.concatenate([-v[::-1, 3], v[:, 3]])
z = c + a * np.cos(th) + 1j * b * np.sin(th)
R = max(a, b)
u = ((z - c) / R)[:, None] ** np.arange(7)
p = np.linalg.lstsq(u.real, ln, rcond=None)[0]
g = ln + 1j * arg - u @ p
step = np.angle(np.exp(1j * np.diff(g.imag, append=g.imag[:1])))
N = int(round(step.sum() / (2 * np.pi)))
for k in np.argsort(-abs(step))[:14]:
    if th[k] >= 0:
        print(f"step {step[k]:+.2f} between {z[k]:.4f} and {z[(k + 1) % len(z)]:.4f}")
raise SystemExit
g = g.real + 1j * (g.imag[0] + np.concatenate([[0], np.cumsum(step[:-1])]))
per = np.append(g, g[0] + 2j * np.pi * N) - 1j * N * np.append(th, th[0] + 2 * np.pi)
per[-1] = per[0]
spline = CubicSpline(np.append(th, th[0] + 2 * np.pi), per, bc_type="periodic")
m_ = 40000
x = -np.pi + 2 * np.pi * (np.arange(m_) + 0.5) / m_
x = np.where(x < th[0], x + 2 * np.pi, x)
dg = spline(x, 1) + 1j * N
w = c + a * np.cos(x) + 1j * b * np.sin(x)


def inside(s):
    return ((s.real - c) / a) ** 2 + (s.imag / b) ** 2 < 1


ps, D, mu = poles(pos[1])
P = []
for name, _, re_, im in ps:
    for s in (-1, 0, 1):
        if inside(complex(re_, im + s)):
            P += [complex(re_, im + s)] * (2 if name == "omega_2" else 1)
known = [0j, complex(mu)] + [complex(q) for q in kw.get("zeros", "").split(",") if q]
drop = complex(kw["drop"]) if "drop" in kw else None
Z = []
for w0 in known:
    if drop is not None and abs(w0 - drop) < 1e-6:
        continue
    for q in (w0, w0.conjugate()):
        for s in (-1, 0, 1):
            if inside(q + 1j * s) and all(abs(q + 1j * s - y) > 1e-5 for y in Z):
                Z.append(q + 1j * s)
count = N - len(Z) + len(P)
K = max(count, 3)
T = np.array([(((w - c) / R) ** m * dg).sum() / m_ / 1j - sum(((q - c) / R) ** m for q in Z) + sum(((q - c) / R) ** m for q in P)
              for m in range(2 * K + 1)])
print(f"{len(th)} points about {c}: {N} turns, at most {np.abs(step).max():.2f} rad, {len(Z)} known zeros, {len(P)} poles, "
      f"{count} zeros unknown; moment 0 gives {T[0].real:.4f}{T[0].imag:+.4f}i")
if count > 0:
    H = np.array([[T[i + j] for j in range(count)] for i in range(count)])
    H1 = np.array([[T[i + j + 1] for j in range(count)] for i in range(count)])
    for q in sorted(np.linalg.eigvals(np.linalg.solve(H, H1)) * R + c, key=lambda y: (y.real, y.imag)):
        print(f"  unknown zero near {q.real:.6f}{q.imag:+.6f}i")
sys.exit(1 if count else 0)
