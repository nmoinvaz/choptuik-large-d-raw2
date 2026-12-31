# rule tones with the next order, the integral taken along the real S axis: t_real.py K J M [S_m]
exec(open('D:/choptuik-moderule-out/t_next3.py').read().split('def piece(')[0])
import mode_tones as MT
from flint import arb, ctx
ctx.prec = 240
k, J = int(ARGS[0]), int(ARGS[1]); SM = float(ARGS[2]) if len(ARGS) > 2 else 3.0
st = MT.State(f'D:/choptuik-moderule-out/in/I1326-tones-dh170/states/n{k}.txt')
c0, _ = MT.background(st, J)
c0 = np.array([float(v.mid()) for v in c0])
C, nu0, out = R.predict_solution(k)
w, a = C.w, st.af
ap = w * w * a / 2
def closed_c(S):
    return C.c(2 * np.asarray(S, complex) / w ** 2)
def state_c2(S):
    v = np.asarray(S) / (np.asarray(S) + ap)
    d = c0.copy(); d[0] -= 1; d[1] = 0
    cl1 = (closed_c(1e-6) - closed_c(-1e-6)) / 2e-6 * ap
    d[1] = c0[1]
    total = np.polynomial.polynomial.polyval(v, c0) - closed_c(S)
    return (total - (c0[1] - cl1) * v).real * w * w
sol = solve_ivp(lambda S, U: CHier(NHH).rhs(S, U), [0, SM], (lambda y0: np.concatenate([np.stack([y0, 0 * y0, 0 * y0]).ravel(), np.stack([0 * y0 + 1, 0 * y0, 0 * y0]).ravel()]).astype(complex))(LC.pendulum(C.th0, (NHH := 96 if C.th0 >= .02 else 128))[2]), method='DOP853', dense_output=True, rtol=1e-9, atol=1e-12)
assert sol.status == 0
def hier_c2(S):
    U = sol.sol(np.asarray(S)).reshape(2, LC.ORD, NHH, -1)
    return U[1, 2].mean(0).real
XG, WG = np.polynomial.legendre.leggauss(200)
x, wt = (XG + 1) / 2, WG / 2
def dN(c2, lam, t1):
    S1 = w * w * t1 / 2
    # real axis, crowded at 0
    S = SM * x ** 2; dS = 2 * SM * x * wt
    c = closed_c(S); r = track(np.sqrt(c ** 2 - 8 * lam * S / w ** 2), 1.0)
    I = np.sum(c2(S) * (2 * c ** 2 - 8 * lam * S / w ** 2) / (4 * S ** 2 * r) * dS)
    tau = np.sin(math.pi * x / 2); dt = math.pi / 2 * np.cos(math.pi * x / 2) * wt
    S = SM + (S1 - SM) * tau
    c = closed_c(S); r2 = track(np.sqrt(c ** 2 - 8 * lam * S / w ** 2), r[-1])
    tail = np.sum(c2(np.array([SM]))[0] * (2 * c ** 2 - 8 * lam * S / w ** 2) / (4 * S ** 2 * r2) * (S1 - SM) * dt)
    return -(I + tail) / (2j * math.pi), -tail / (2j * math.pi)
def track(z, prev):
    out = np.empty_like(z)
    for i, v in enumerate(z):
        if abs(v - prev) > abs(v + prev): v = -v
        out[i] = prev = v
    return out
rows = [r for r in T if int(r['solution']) == k]
ch = R.Chain(C, 1j * C.w)
res = {'closed': [], 'stored': [], 'hier': []}
print('solution', k, 'J', J, 'S_m', SM, ' c2 at S = .05 .2 1 3: stored', np.round(state_c2(np.array([.05, .2, 1, SM])), 4), 'hier', np.round(hier_c2(np.array([.05, .2, 1, SM])), 4))
for r in rows:
    m = k - 1 - int(r['dot']); lam, t1, t2 = out[m]
    avg = complex(float(r['growth_averaged']) - 2, float(r['freq_averaged']))
    res['closed'].append(abs(lam - avg))
    line = f"  dot {r['dot']} miss closed {abs(lam-avg):.3f}"
    for name, c2 in (('stored', state_c2), ('hier', hier_c2)):
        def f(z):
            v = ch.nu(z); d, tail = dN(c2, z, ch.t1); return v + d + m + 0.5, d, tail
        z0 = lam; f0, d0, tail = f(z0)
        dv = (ch.nu(z0 + 1e-4) - ch.nu(z0)) / 1e-4
        z1 = z0 - f0 / dv
        for _ in range(12):
            f1 = f(z1)[0]
            z2 = z1 - f1 * (z1 - z0) / (f1 - f0); z0, f0, z1 = z1, f1, z2
            if abs(z1 - z0) < 1e-5: break
        res[name].append(abs(z1 - avg))
        line += f" | {name} {abs(z1-avg):.3f} dN {d0:.3f} tail {abs(tail):.3f}"
    print(line, flush=True)
for n, v in res.items():
    print(f'solution {k} {n}: mean {np.mean(v):.4f} max {max(v):.4f}')
