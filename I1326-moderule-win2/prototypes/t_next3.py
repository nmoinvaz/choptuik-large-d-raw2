# tones of the rule with the next order of the closed profile: t_next3.py K[,K...] [N]
import sys, math, time, csv
import numpy as np
from scipy.integrate import solve_ivp
sys.argv, ARGS = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath'); sys.path.insert(0, 'D:/choptuik-moderule/solver/inner_conv')
import mode_rule as R
import limit_center as LC
NH = int(ARGS[1]) if len(ARGS) > 1 else 96
T = list(csv.DictReader(open('D:/choptuik-moderule/solver/newmath/mode_tones_table.csv')))

def cmul(s, o):
    if not isinstance(o, LC.Jet): return LC.Jet(s.a * o)
    out = np.zeros(np.broadcast_shapes(s.a.shape, o.a.shape), np.result_type(s.a, o.a))
    for i in range(LC.ORD):
        for j in range(LC.ORD - i): out[i + j] += s.a[i] * o.a[j]
    return LC.Jet(out)
LC.Jet.__mul__ = LC.Jet.__rmul__ = cmul

class CHier(LC.Hier):
    def D(s, F, n): return np.fft.ifft(((1j * s.k) ** n * s.mask) * np.fft.fft(F, axis=-1), axis=-1)

def ray(th0, S1, N):
    """C0 and C2 (means of c at orders 0 and 2) along S = S1 tau, tau in [0, 1]"""
    H = CHier(N); H.nu = 0.0
    y0 = LC.pendulum(th0, N)[2]
    U0 = np.zeros((2, LC.ORD, N), complex); U0[0, 0] = y0; U0[1, 0] = 1
    sol = solve_ivp(lambda t, U: S1 * H.rhs(S1 * t, U), [0, 1], U0.ravel(), method='DOP853', dense_output=True, rtol=1e-8, atol=1e-11)
    if sol.status: raise RuntimeError(sol.message)
    def at(tau):
        U = sol.sol(tau).reshape(2, LC.ORD, N, -1)
        return U[1, 0].mean(0), U[1, 2].mean(0)
    return at

XG, WG = np.polynomial.legendre.leggauss(96)
NEAR = len(ARGS) > 2

def piece(C, th0, lam, u_end, N, plant=None):
    """int_0^{u_end} c2 (2 c^2 - 4 lam u)/(4 S^2 sqrt(c^2 - 4 lam u)) dS with S = omega^2 u/2, and the check of c0 on the way"""
    S1 = C.w ** 2 * u_end / 2
    x = (XG + 1) / 2; tau = np.sin(math.pi * x / 2); dt = math.pi / 2 * np.cos(math.pi * x / 2) * WG / 2
    S = S1 * tau; u = 2 * S / C.w ** 2
    if plant:
        c0, c2 = C.c(u), plant(S); err = 0
    else:
        at = ray(th0, S1, N); c0, c2 = at(tau); err = np.max(np.abs(c0 - C.c(u)))
    cc = C.c(u)
    lin = np.linspace(0, 1, 400)[:, None] * u[None, :]
    r = np.empty_like(cc)
    w = np.sqrt(cc ** 2 - 4 * lam * u)
    prev = 1.0
    for i, z in enumerate(w):
        if abs(z - prev) > abs(z + prev): z = -z
        r[i] = prev = z
    return np.sum(c2 * (2 * cc ** 2 - 4 * lam * u) / (4 * S ** 2 * r) * S1 * dt), err

def dnu(C, th0, lam, t1, t2, N, plant=None):
    a, e1 = piece(C, th0, lam, t1, N, plant)
    b, e2 = piece(C, th0, lam, t2, 48, plant) if plant or NEAR else (0j, 0)
    return -(a - b) / (2j * math.pi), max(e1, e2), -b / (2j * math.pi)
