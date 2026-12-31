# N(lam') with the closed c0 and with the stored c0 (Pade), on the path t_near -> w -> t_far: t_wkb.py K J L
exec(open('D:/choptuik-moderule-out/t_pade.py').read().split("Ls = [int(v)")[0])
L = int(ARGS[2])
def track(z, prev):
    out = np.empty_like(z)
    for i, v in enumerate(z):
        if abs(v - prev) > abs(v + prev): v = -v
        out[i] = prev = v
    return out
p, q = pade(L)
def c_stored(S):
    v = np.asarray(S, complex) / (np.asarray(S, complex) + ap)
    return polyval(v, p) / polyval(v, q)
XG, WG = np.polynomial.legendre.leggauss(400)
def turning(c, lam, S):
    for i in range(60):
        f = c(S) ** 2 - 8 * lam * S / w ** 2
        h = 1e-6
        d = (c(S + h) ** 2 - c(S - h) ** 2) / (2 * h) - 8 * lam / w ** 2
        step = -f / d
        if abs(step) > 0.04: step *= 0.04 / abs(step)
        S = S + step
        if abs(step) < 1e-11: return S
    raise RuntimeError('no turning point')
def N(c, lam, Sn, Sf, via, parts=False):
    """(1/2 pi i) int c sqrt(c^2 - 4 lam u)/(2 u^2) du from Sn through via to Sf: minus nu; u = 2 S/omega^2"""
    pts = [0j + 0 for _ in ()]
    total = []
    # the root at via, continued from 1 at S = 0
    t = np.linspace(0, 1, 400) * via
    r0 = track(np.sqrt(c(t) ** 2 - 8 * lam * t / w ** 2), 1.0)[-1]
    for end in (Sn, Sf):
        x = (XG + 1) / 2; tau = np.sin(math.pi * x / 2); dt = math.pi / 2 * np.cos(math.pi * x / 2) * WG / 2
        S = via + (end - via) * tau
        cc = c(S); r = track(np.sqrt(cc ** 2 - 8 * lam * S / w ** 2), r0)
        total.append(np.sum(cc * r * w ** 2 / (4 * S ** 2) * (end - via) * dt) / (2j * math.pi))
    return (total[1] - total[0]), total
rows = [r for r in T if int(r['solution']) == k]
ch = R.Chain(C, 1j * C.w)
for r in rows:
    m = k - 1 - int(r['dot']); lam, t1, t2 = out[m]
    avg = complex(float(r['growth_averaged']) - 2, float(r['freq_averaged']))
    ch.to(avg)
    Sf, Sn = w * w * ch.t1 / 2, w * w * ch.t2 / 2
    via = -0.12j
    a, pa = N(closed_c, avg, Sn, Sf, via)
    line = f"dot {r['dot']} m {m}: at the averaged tone, N + m + 1/2 closed {-ch.nu(avg)-m-0.5:.4f} (check {a-m-0.5:.4f})"
    try:
        sf, sn = turning(c_stored, avg, Sf), turning(c_stored, avg, Sn)
        b, pb = N(c_stored, avg, sn, sf, via)
        line += f" | stored {b-m-0.5:.4f}  near part {-(pb[0]-pa[0]):.4f} far part {pb[1]-pa[1]:.4f}  S_near {Sn:.3f} -> {sn:.3f}  S_far {Sf:.3f} -> {sf:.3f}"
    except RuntimeError as e:
        line += f" | stored: {e}"
    print(line, flush=True)
