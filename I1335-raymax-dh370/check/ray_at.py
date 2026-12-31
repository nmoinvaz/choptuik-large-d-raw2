"""ray_indep.py STATE.npz [--mutate=at]: the most a light ray turns inside the light cone of a stored echoing solution, by
equations and an integrator of its own.  With s the radial cosine and c = sqrt(1 - s^2) in the rest frame of r, and tau = -ln(-t),
    x' = x + alpha s / a,   phi' = alpha c / x,   s' = c^2 [ alpha/(a x) - alpha_x/a - s (a_tau + x a_x)/a ]
(L conserved; the terms with a_r of the momentum equation cancel).  Fields: Chebyshev in x^2 times Fourier in tau, summed directly.
--mutate=at leaves out the time derivative of a.  Prints the largest turn over aims and phases of rays from x = 0.995."""
import sys, time
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
MUT = "--mutate=at" in sys.argv
f = [a for a in sys.argv[1:] if not a.startswith("--")][0]
z = np.load(f); F, om, n = z["F"], float(z["om"]), float(z["n"]); m, N = F.shape[1], F.shape[2]
u = np.cos(np.pi * np.arange(m) / (m - 1)); Vi = np.linalg.inv(C.chebvander(u, m - 1))
def coef(G):
    c = Vi @ (np.fft.rfft(G, axis=1) / N); c[:, 1:] *= 2
    if N % 2 == 0: c[:, -1] /= 2
    k = np.abs(c).max(1) > 1e-11; j = np.abs(c).max(0) > 1e-11; K = np.max(np.nonzero(k)) + 1; M = np.max(np.nonzero(j)) + 1
    return c[:K, :M]
A, L = coef(F[2]), coef(F[2] * F[3]); K, M = max(A.shape[0], L.shape[0]), max(A.shape[1], L.shape[1])
pad = lambda c: np.pad(c, ((0, K - c.shape[0]), (0, M - c.shape[1]))); A, L = pad(A), pad(L); T = np.pi / om; ks = np.arange(M)
dA, dL = (C.chebder(np.vstack([c, np.zeros((1, M))]), axis=0) for c in (A, L)); dA, dL = (np.vstack([d, np.zeros((K - d.shape[0], M))]) if d.shape[0] < K else d[:K] for d in (dA, dL))
def fields(x, t):
    x = np.minimum(np.atleast_1d(x), 1.0); B = C.chebvander(1 - 2 * x * x, K - 1); E = np.exp(1j * om * np.outer(np.atleast_1d(t), ks))
    ev = lambda c, e: np.einsum("ij,ij->i", B @ c, e).real
    return ev(A, E), ev(L, E), -4 * x * ev(dA, E), -4 * x * ev(dL, E), ev(A, E * 1j * om * ks)
def rhs(t, x, s):
    a, al, ax, alx, at = fields(x, t); c = np.sqrt(np.maximum(1 - s * s, 0)); at = 0 if MUT else at + x * ax
    return x + al * s / a, al * c / x, c * c * (al / (a * x) - alx / a - s * at / a)
def many(q, t0, steps=50, halves=14):
    x = np.full(q.size, 0.995); s = -np.cos(np.exp(q)); ph = np.zeros(q.size); on = np.arange(q.size); t = t0.copy(); h = T / steps; X, S_, P = x.copy(), s.copy(), ph
    for _ in range(halves * steps):
        # where the ray passes close to the center the step is cut to a tenth
        sub = 8 if np.min(X) < 0.03 else 1
        for _ in range(sub):
            d = h / sub; k1 = rhs(t, X, S_); k2 = rhs(t + d / 2, X + d / 2 * k1[0], S_ + d / 2 * k1[2]); k3 = rhs(t + d / 2, X + d / 2 * k2[0], S_ + d / 2 * k2[2]); k4 = rhs(t + d, X + d * k3[0], S_ + d * k3[2])
            X = np.maximum(X + d / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), 1e-6); S_ = np.clip(S_ + d / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]), -1, 1)
            P[on] += d / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); t = t + d
        ok = X < 1; X, S_, t, on = X[ok], S_[ok], t[ok], on[ok]
        if not on.size: break
    return P / np.pi
def one(v, rtol=1e-9):
    g = lambda t, y: [float(np.ravel(w)[0]) for w in rhs(t, y[0], y[2])]; ev = lambda t, y: y[0] - 1; ev.terminal = True; ev.direction = 1
    r = solve_ivp(g, (v[1], v[1] + 40 * T), [0.995, 0.0, -np.cos(np.exp(v[0]))], method="DOP853", rtol=rtol, atol=1e-11, events=ev); return r.y[1, -1] / np.pi, (r.t[-1] - v[1]) / T
at_ = next((a[5:] for a in sys.argv if a.startswith("--at=")), None)
if at_:    # --at=AIM,PHASE: one given ray, PHASE a fraction of the whole echo, and its two neighbors in aim
    aim, ph = map(float, at_.split(","))
    for k in (0.98, 1, 1.02): v, life = one([np.log(aim * k), ph * 2 * T], 1e-10); print(f"{f.split('/')[-1]}: aim {aim * k:.6e} rad, phase {ph:.4f} of an echo: {v:.4f} pi, inside for {life:.2f} half echoes", flush=True)
    sys.exit(0)
t0 = time.time(); Q, P0 = (g.ravel() for g in np.meshgrid(np.linspace(np.log(2e-4), np.log(0.02), 36), np.linspace(0, T, 16, endpoint=False))); turn = many(Q, P0)
best = np.argsort(turn)[::-1][:3]; print(f"{f.split('/')[-1]}: D {n + 2:g}, {K} x {M} coefficients kept; coarse best {turn[best].round(4)}  [{time.time() - t0:.0f} s]", flush=True)
res = [minimize(lambda v: -one(v, 1e-7)[0], [Q[j], P0[j]], method="Nelder-Mead", options=dict(initial_simplex=[[Q[j], P0[j]], [Q[j] + .06, P0[j]], [Q[j], P0[j] + T / 30]], xatol=1e-5, fatol=1e-6, maxfev=140)) for j in best[:2]]
r = min(res, key=lambda r: r.fun); v, life = one(r.x, 1e-10); print(f"  most turning {v:.4f} pi, aim {np.exp(r.x[0]):.4e} rad, phase {r.x[1] / T % 1:.4f} of a half echo, inside for {life:.2f} half echoes  [{time.time() - t0:.0f} s]")
