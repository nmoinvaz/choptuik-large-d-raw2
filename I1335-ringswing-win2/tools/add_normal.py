p = 'solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()
new = '''# ------------------------------------------------------------------------------------------------ the next orders of the driven oscillator
def resonant_form(J, ring, m, sval, W, divisor="omega", sign=1.0):
    """{(a, b): c} of K in the frame that turns with harmonic m, from the jets J (times, dx, dpi) of the rays' Hamiltonian at its static ring: the resonant normal
    form to weight W, where |w| has weight 1, s weight 3 and n - m weight 2.  Weight 4 is (n - m)|w|^2 - kappa |w|^4 / 2 + s F (w + conj w); 5 adds the drive of
    harmonic 2 m on w^2; 6 adds the change of kappa and of the drive with the amplitude and the drive of harmonic 3 m on w^3.
    divisor: the frequency in the denominators, the static ring's ("omega") or the whole number ("m", with (n - m)|w|^2 as a term of weight 4)"""
    M = J.shape[0]; T = ring["T"]; om = ring["omega"]
    Z = np.array([[T[0, 0], T[0, 1]], [T[1, 0], T[1, 1]]]) @ np.array(ZQ)                       # (dx, dpi) = Z (z, conj z)
    X = np.zeros((NJ + 1, NJ + 1), complex); X[1, 0] = Z[0, 0]; X[0, 1] = Z[0, 1]
    Y = np.zeros((NJ + 1, NJ + 1), complex); Y[1, 0] = Z[1, 0]; Y[0, 1] = Z[1, 1]
    one = np.zeros((NJ + 1, NJ + 1), complex); one[0, 0] = 1
    xp, yp = [one], [one]
    for _ in range(NJ):
        xp.append(jmul(xp[-1], X)); yp.append(jmul(yp[-1], Y))
    S = np.zeros((M, NJ + 1, NJ + 1), complex)
    for i in range(NJ + 1):
        for j in range(NJ + 1 - i):
            S += J[:, i:i + 1, j:j + 1] * jmul(xp[i], yp[j])
    a_, b_ = np.meshgrid(np.arange(NJ + 1), np.arange(NJ + 1), indexing="ij")
    deg = a_ + b_
    mean = S.mean(0); pulse = sval * (S - mean)
    k = np.fft.fftfreq(M, 1.0 / M)
    d_theta = lambda v: np.fft.ifft(1j * k[:, None, None] * np.fft.fft(v, axis=0), axis=0)
    base = om if divisor == "omega" else float(m)

    H = {}
    def add(D, w, v):
        if w <= W:
            D[w] = D[w] + v if w in D else v
    quad = np.zeros_like(mean); quad[1, 1] = base
    add(H, 2, np.broadcast_to(quad, S.shape).copy())
    if divisor == "m":
        rest = np.zeros_like(mean); rest[1, 1] = om - m
        add(H, 4, np.broadcast_to(rest, S.shape).copy())
    for d in range(3, NJ + 1):
        add(H, d, np.broadcast_to(np.where(deg == d, mean, 0), S.shape).copy())
    for d in range(1, NJ + 1):
        add(H, 3 + d, np.where(deg == d, pulse, 0))

    def br(f, g):
        return -1j * sign * (jmul(jdx(f), jdp(g)) - jmul(jdp(f), jdx(g)))

    def lie(G, w_max):
        """exp(L) H - sum_n L^n (dG/dtheta) / (n + 1)!, L F = {F, G}, weight by weight up to w_max"""
        total = {}
        term = {w: v for w, v in H.items() if w <= w_max}
        n = 0
        while term:
            for w, v in term.items():
                total[w] = total[w] + v if w in total else v
            n += 1
            new = {}
            for w1, f in term.items():
                for p, g in G.items():
                    w = w1 + p - 2
                    if w <= w_max:
                        new[w] = new[w] + br(f, g) / n if w in new else br(f, g) / n
            term = new
        term = {p: d_theta(g) for p, g in G.items() if p <= w_max}
        n = 0
        while term:
            for w, v in term.items():
                total[w] = total[w] - v / math.factorial(n + 1) if w in total else -v / math.factorial(n + 1)
            n += 1
            new = {}
            for w1, f in term.items():
                for p, g in G.items():
                    w = w1 + p - 2
                    if w <= w_max:
                        new[w] = new[w] + br(f, g) if w in new else br(f, g)
            term = new
        return total

    G, K = {}, {}
    res = (np.rint(k)[:, None, None] == m * (a_ - b_)[None, :, :])
    div = base * (a_ - b_)[None, :, :] - k[:, None, None]
    for w in range(3, W + 1):
        R = lie(G, w).get(w)
        if R is None:
            continue
        F = np.fft.fft(R, axis=0) / M
        for t in np.argwhere(res & (np.abs(F) > 0) & (deg <= w)[None, :, :]):
            key = (int(t[1]), int(t[2])); K[key] = K.get(key, 0) + F[tuple(t)]
        g = np.where(res | (np.abs(div) < 1e-9), 0, 1j * F / np.where(np.abs(div) < 1e-9, 1, div))
        G[w] = np.fft.ifft(g, axis=0) * M
    K[(1, 1)] = K.get((1, 1), 0) + (base - m)
    return K


def poly_derivs(K, q, p):
    """gradient and Hessian in (Q, P), w = (Q + i P) / sqrt 2, of K = sum c w^a conj w^b"""
    w = (q + 1j * p) / math.sqrt(2); v = w.conjugate()
    fw = fv = fww = fvv = fwv = 0j
    for (a, b), c in K.items():
        if a:
            fw += c * a * w ** (a - 1) * v ** b
        if b:
            fv += c * b * w ** a * v ** (b - 1)
        if a > 1:
            fww += c * a * (a - 1) * w ** (a - 2) * v ** b
        if b > 1:
            fvv += c * b * (b - 1) * w ** a * v ** (b - 2)
        if a and b:
            fwv += c * a * b * w ** (a - 1) * v ** (b - 1)
    r = 1 / math.sqrt(2)
    gq = r * (fw + fv); gp = 1j * r * (fw - fv)
    hqq = (fww + 2 * fwv + fvv) / 2; hpp = -(fww - 2 * fwv + fvv) / 2; hqp = 1j * (fww - fvv) / 2
    return np.array([gq.real, gp.real]), np.array([[hqq.real, hqp.real], [hqp.real, hpp.real]])


class Forms:
    """the static ring and the jets of the Hamiltonian at each D, kept"""

    def __init__(s, sol, st, hint):
        s.sol, s.st, s.hint, s.cache = sol, st, hint, {}

    def at(s, D):
        if D not in s.cache:
            mu, G = s.sol.at(D, s.st)
            h = Ham(mu, G, "ham", M=128)
            r = center(Ham(mu, G, "ham"), hint=s.hint)
            nf = normal_form(r["A"], r["K"], r["H"], 0)
            s.cache[D] = (h.jets(r["x"], r["p"]), dict(omega=nf["omega"], T=nf["T"]), r)
        return s.cache[D]

    def fold(s, m, sval, W, u0, divisor="omega", sign=1.0):
        """(Q, P, D) where grad K = 0 and det Hess K = 0, by Newton, or None"""
        u = np.array(u0, float)

        def eq(q, p, D):
            J, ring, _ = s.at(D)
            g, h = poly_derivs(resonant_form(J, ring, m, sval, W, divisor, sign), q, p)
            return np.array([g[0], g[1], h[0, 0] * h[1, 1] - h[0, 1] ** 2])
        for _ in range(30):
            g = eq(*u); Jm = np.zeros((3, 3))
            for i, h in enumerate((1e-6, 1e-6, 1e-6)):
                e = np.zeros(3); e[i] = h
                Jm[:, i] = (eq(*(u + e)) - g) / h
            try:
                d = np.linalg.solve(Jm, g)
            except np.linalg.LinAlgError:
                return None
            lim = min(1.0, 0.05 / max(abs(d[0]), abs(d[1]), 1e-30), 0.02 / max(abs(d[2]), 1e-30))
            u = u - lim * d
            if not (3.05 < u[2] < 4.2) or np.hypot(u[0], u[1]) > 1.2:
                return None
            if np.abs(d).max() < 3e-8:
                return u
        return None


def cmd_normal():
    """each further pair's end from the resonant normal form, weight by weight (--W=4,5,6,7,8), against the end on the full equations (--ends) at each s.  At
    small s the miss in D must fall faster with each weight, as s^((W - 2) / 3) or better.  --divisor=m takes the whole number in the denominators;
    --mutate=sign turns every bracket around"""
    bg = KW["bg"]; rows = []; sols = {}; divisor = KW.get("divisor", "omega"); sign = -1.0 if MUT == "sign" else 1.0
    ends = {(r["name"], r["family"], float(r["s"])): r for r in read_csv(KW["ends"])}
    Ws = [int(v) for v in KW.get("W", "4,5,6,7,8").split(",")]
    svals = [float(v) for v in KW.get("s", "0.001,0.003,0.01,0.03,0.1,0.3,1").split(",")]
    for name, k, pair, m, Dtrue in chosen():
        if not m:
            continue
        sol = sols.setdefault(k, Solution(k, bg)); miss = {}; prev = {}
        for sval in svals:
            e = ends[(name, "ham", sval)]; De = float(e["D_end"]); st = sol.stencil(De)
            mu, G = sol.at(De, st); r = center(Ham(mu, G, "ham"))
            H = Ham(mu, G, "ham").harmonics(r["x"], r["p"], 2 * m + 2)
            nf = normal_form(r["A"], r["K"], H, m)
            c = substitute(substitute(H[m], nf["T"]), ZQ)[1, 0]
            w0 = -float(np.cbrt(sval * nf["F"] / (2 * nf["kappa"]))) * np.conj(c) / abs(c)
            F = Forms(sol, st, (r["x"], r["p"]))
            guess = (math.sqrt(2) * w0.real, math.sqrt(2) * w0.imag, De)
            for W in Ws:
                u = F.fold(m, sval, W, prev.get(W, guess) if W not in prev else prev[W], divisor, sign)
                if u is None:
                    u = F.fold(m, sval, W, guess, divisor, sign)
                if u is None:
                    print(f"  {name} s {sval:g} weight {W}: no fold", flush=True)
                    rows.append([name, m, sval, W, divisor, "", "", ""])
                    continue
                prev[W] = u
                miss[(sval, W)] = float(u[2]) - De
                rows.append([name, m, sval, W, divisor, float(u[2]), float(u[2]) - De, float(np.hypot(u[0], u[1]) / math.sqrt(2))])
                print(f"  {name} s {sval:g} weight {W}: D_end {u[2]:.7f}, minus the full equations {u[2] - De:+.3e}, |w| {np.hypot(u[0], u[1]) / math.sqrt(2):.4f}", flush=True)
        a, b = svals[0], 0.01
        for W in (4, 5, 6):
            if W in Ws and (a, W) in miss and (b, W) in miss:
                p = math.log(abs(miss[(b, W)] / miss[(a, W)])) / math.log(b / a)
                check(f"{name} weight {W}: the miss falls as s^((W - 2) / 3) or faster", p > (W - 2) / 3 - 0.12, f"power {p:.3f} from s {a:g} to {b:g}")
            elif W in Ws:
                check(f"{name} weight {W}: folds found at s {a:g} and {b:g}", False, "missing")
    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["name", "whole", "s", "weight", "divisor", "D_end", "D_end_minus_exact", "merge_distance"], rows)
    finish()


'''
mark = "# ------------------------------------------------------------------------------------------------ steps 5 and 7"
assert s.count(mark) == 1
s = s.replace(mark, new + mark)
s = s.replace("predict=cmd_predict, blind=cmd_blind)", "predict=cmd_predict, blind=cmd_blind, normal=cmd_normal)")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
