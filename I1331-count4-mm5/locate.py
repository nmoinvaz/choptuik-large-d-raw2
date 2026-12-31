"""Where the zeros of det M beyond the known ones lie inside an ellipse of a ring log, from moments of d log det on it.

usage: locate.py LOG STATE WORKTREE [--zeros=x+yj,...] [--drop=x+yj] [--moments=K]
The sum of z^m over zeros less poles inside is (1/2 pi i) of the integral of z^m d log det. The known zeros (0, mu and
--zeros, conjugates and shifts by i too) are taken out and the poles put back; what is left belongs to the unknown ones.
--drop leaves one known zero out, so that it must be found again.
"""
import re
import sys
import numpy as np

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
sys.path.insert(0, pos[2] + "/solver/rt")
from rt_shoot_poles import poles

text = open(pos[0]).read()
v = np.array([[float(x) for x in m] for m in re.findall(r"^  at (\S+) (\S+)i ln\|det\| (\S+) arg (\S+)$", text, re.M)])
z, ln, arg = v[:, 0] + 1j * v[:, 1], v[:, 2], v[:, 3]
mid = (z.real.max() + z.real.min()) / 2
low = z.imag > 0
z, ln, arg = (np.concatenate([x, w[low][::-1]]) for x, w in ((z, z.conj()), (ln, ln), (arg, -arg)))
n = len(z)
t = 2 * np.pi * (np.arange(n) + 0.5) / n
a = (z.real - mid) @ np.cos(t) / (np.cos(t) @ np.cos(t))
b = z.imag @ np.sin(t) / (np.sin(t) @ np.sin(t))
assert np.abs(z - (mid + a * np.cos(t) + 1j * b * np.sin(t))).max() < 1e-6, "not an ellipse in order"
R = max(a, b)
u = ((z - mid) / R)[:, None] ** np.arange(7)
p = np.linalg.lstsq(u.real, ln, rcond=None)[0]
g = ln + 1j * arg - u @ p
step = np.angle(np.exp(1j * np.diff(g.imag, append=g.imag[:1])))
N = int(round(step.sum() / (2 * np.pi)))
phase = g.imag[0] + np.concatenate([[0], np.cumsum(step[:-1])])
h = g.real + 1j * (phase - N * t)
k = np.fft.fftfreq(n, 1 / n)
k[n // 2] = 0
dh = np.fft.ifft(1j * k * np.fft.fft(h)) + 1j * N
K = int(kw.get("moments", 6))
S = np.array([(((z - mid) / R) ** m * dh).sum() / n / 1j for m in range(2 * K + 1)])


def inside(w):
    return ((w.real - mid) / a) ** 2 + (w.imag / b) ** 2 < 1


ps, D, mu = poles(pos[1])
P = []
for name, _, re_, im in ps:
    for s in (-1, 0, 1):
        if inside(complex(re_, im + s)):
            P += [complex(re_, im + s)] * (2 if name == "omega_2" else 1)
known = [0j, complex(mu)] + [complex(x) for x in kw.get("zeros", "").split(",") if x]
drop = complex(kw["drop"]) if "drop" in kw else None
Z = []
for w0 in known:
    if drop is not None and abs(w0 - drop) < 1e-6:
        continue
    for w in (w0, w0.conjugate()):
        for s in (-1, 0, 1):
            if inside(w + 1j * s) and all(abs(w + 1j * s - x) > 1e-6 for x in Z):
                Z.append(w + 1j * s)
T = np.array([S[m] - sum(((w - mid) / R) ** m for w in Z) + sum(((w - mid) / R) ** m for w in P) for m in range(2 * K + 1)])
count = N - len(Z) + len(P)
print(f"{n} points about {mid:.4g}: {N} turns, {len(Z)} known zeros, {len(P)} poles, {count} zeros unknown; "
      f"moment 0 gives {T[0].real:.4f}{T[0].imag:+.4f}i, |moments 1..3| of the rest {', '.join(f'{abs(x):.1e}' for x in T[1:4])}")
if 0 < count <= K:
    H = np.array([[T[i + j] for j in range(count)] for i in range(count)])
    H1 = np.array([[T[i + j + 1] for j in range(count)] for i in range(count)])
    for w in sorted(np.linalg.eigvals(np.linalg.solve(H, H1)) * R + mid, key=lambda x: (x.real, x.imag)):
        print(f"  unknown zero near {w.real:.6f}{w.imag:+.6f}i")
sys.exit(1 if count else 0)
