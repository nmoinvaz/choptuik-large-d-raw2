"""threshold strength of a pulse of width W falling from distance 12, D 4, by bisection of the outcome. usage: wall.py W > line of json"""
import sys, json, numpy as np
W = float(sys.argv[1]); N, L = 700, 42.0; dr = L / N; r = (np.arange(N) + 0.5) * dr; r3 = (np.arange(N + 1) * dr) ** 3
def metric(P, Q):
    s = 2 * np.pi * r * (P * P + Q * Q); I = np.exp(2 * (np.cumsum(s) - s / 2) * dr); m = np.cumsum(r * s * I * dr) / I - r * s * dr / 2
    a2 = 1 / np.maximum(1 - 2 * m / r, 1e-9); al = np.exp(np.cumsum(m * a2 / r**2 + s) * dr); return m, np.sqrt(a2), al / (al[-1] * np.sqrt(a2[-1]))
def rhs(P, Q):
    m, a, al = metric(P, Q); F = al / a * Q; H = r**2 * al / a * P; Fg = np.r_[F[0], F, 2 * F[-1] - F[-2]]
    dQ = 3 * np.diff(np.r_[0, (H[:-1] + H[1:]) / 2, H[-1]]) / np.diff(r3); dP = (Fg[2:] - Fg[:-2]) / (2 * dr)
    v, w = (np.r_[g * u[1], g * u[0], u, u[-1], u[-1]] for u, g in ((P, -1), (Q, 1))); d = lambda v: -0.005 / dr * (v[4:] - 4 * v[3:-1] + 6 * v[2:-2] - 4 * v[1:-3] + v[:-4])
    return dP + d(v), dQ + d(w)
def ends(A):
    phi = A * np.exp(-((r - 12) / W) ** 2); P = np.gradient(phi, dr); Q = P + phi / r; dt = 0.4 * dr; top = 0
    for k in range(int(28 / dt)):
        if k % 5 == 0:
            m = metric(P, Q)[0]; c = float((2 * m / r).max()); top = max(top, c)
            if not np.isfinite(c) or c > 0.9: return "black hole", top
            if k * dt > 18 and c < 0.25: return "spreads", top
        k1 = rhs(P, Q); k2 = rhs(P + dt / 2 * k1[0], Q + dt / 2 * k1[1]); k3 = rhs(P + dt / 2 * k2[0], Q + dt / 2 * k2[1]); k4 = rhs(P + dt * k3[0], Q + dt * k3[1])
        P = P + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); Q = Q + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return "spreads", top
lo, hi, runs = 0.002, 0.08, []
for A in (lo, hi): runs.append((A, *ends(A)))
if runs[0][1] != "spreads" or runs[1][1] != "black hole": print(json.dumps(dict(W=W, error=runs))); sys.exit()
for _ in range(9):
    A = (lo + hi) / 2; e = ends(A); runs.append((A, *e)); lo, hi = (A, hi) if e[0] == "spreads" else (lo, A)
print(json.dumps(dict(W=W, lo=lo, hi=hi, runs=runs)))
