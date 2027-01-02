import csv, sys, time
from pathlib import Path
import numpy as np
DATA = Path('/Users/nathan/Worktrees/choptuik-large-d/readme/paper/family/anc/solution_harmonics.csv')
series, period = {}, {}
for q in csv.DictReader(l for l in DATA.read_text().splitlines() if l[0] != '#'):
    k = int(q['solution']); period[k] = float(q['period']); series.setdefault((k, q['function']), []).append((int(q['n']), float(q['cos_part']), float(q['sin_part'])))
def march(k, M, marks, l0=1e-5, cfl=1.5):
    w0 = 2 * np.pi / period[k]; th = np.pi * np.arange(M) / M
    def diff(odd):
        n = 2 * np.fft.fftfreq(M, 1 / M) + odd; e = np.exp(1j * odd * th)
        m = n.copy()
        if not odd: m[M // 2] = 0
        D = e[:, None] * np.fft.ifft(1j * m[:, None] * np.fft.fft(np.eye(M) * e.conj(), axis=0), axis=0)
        low = e[:, None] * np.fft.ifft(np.exp(-36 * (np.abs(n) / M)[:, None] ** 16) * np.fft.fft(np.eye(M) * e.conj(), axis=0), axis=0)
        return D.real, low.real
    (Do, low), (De, _) = diff(1), diff(0)
    def f(name):
        n, a, b = np.array(series[k, name]).T; x = np.outer(th, n); return np.cos(x) @ a + np.sin(x) @ b
    def rhs(l, X, h, a, e, b):
        g, gb, w = np.exp(e), b / X, h - a / X
        Xl = np.linalg.solve(w0 * De - np.diag(1 - l * (g - gb) / (2 * X)), -gb / 2)
        hx = 2 * (w0 * (Do @ h) - (g - gb) * w / (2 * X)) / ((1 - l) * gb)
        return np.array([Xl, hx * Xl, h * Xl, 2 * w * w / X * Xl, g * Xl])
    h0 = f('center'); h1 = 2 * w0 * (Do @ h0); X = np.full(M, l0 / 2); l = l0; steps = 0
    v = np.array([X, h0 + h1 * X, h0 * X + h1 * X**2 / 2, h1**2 * X**2 / 4, X + h1**2 * X**3 / 12])
    ends = []
    for mark in marks:
        while l < mark - 1e-12:
            k1 = rhs(l, *v)
            speed = np.abs(2 * w0 * k1[0] / ((1 - l) * v[4] / v[0])).max() * M
            dl = min(cfl / speed, 0.01, 0.5 * l, mark - l)
            k2 = rhs(l + dl / 2, *(v + dl / 2 * k1)); k3 = rhs(l + dl / 2, *(v + dl / 2 * k2)); k4 = rhs(l + dl, *(v + dl * k3))
            v = v + dl / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v[1] = low @ v[1]; l += dl; steps += 1
            if not np.isfinite(v).all() or np.abs(v[1]).max() > 1e3: return None
        Xl = rhs(l, *v)[0]; X, h, a = v[0], v[1], v[2]; phi = a / X
        ends.append((X + (1 - l) * Xl, phi + (1 - l) * (h - phi) / X * Xl))
    X1, p1 = ((4 * q - p) / 3 for p, q in zip(*ends[-2:]))
    R, C = f('radius'), f('cone')
    return np.abs(X1 - R).max() / R.max(), np.abs(p1 - C).max() / np.abs(C).max(), steps
