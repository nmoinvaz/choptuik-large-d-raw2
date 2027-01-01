p = 'solver/matter/aim_three.py'
s = open(p, encoding='utf-8', newline='').read()
a = s.index('def refs(kw):')
b = s.index('def main(argv):')
s = s[:a] + '''def refs(kw):
    """solution 3's state at a zero of d phi/du at the center, and its half-echo map.  The state comes straight from the series:
    it is the cone that starts at a zero (cone --zero), out to the past light cone, and C = R1 / (the last half echo's length).
    It is not evolved, unlike aim_tune.refs' states of solutions 1 and 2, because the run's own error at a zero (1e-6) is 200
    times larger half an echo later.  --run=CONE compares it with the state a run from an ordinary cone has at its second zero."""
    from concurrent.futures import ProcessPoolExecutor
    J = int(kw.get("J", 80))
    f = AT._flow(J)
    out = dict(np.load(kw["refs12"]))
    if int(out["J"]) != J:
        raise SystemExit(f"{kw['refs12']} is on J = {int(out['J'])}, not {J}")
    os.makedirs(os.path.dirname(os.path.abspath(kw["out"])), exist_ok=True)
    head = read_head(kw["cone"])
    if "T" not in head:
        raise SystemExit(f"{kw['cone']} does not start at a zero: make it with cone --zero")
    H = AT.data(kw["cone"], f)
    H = H - H[0]
    S = np.sign(f.D20 @ H) * H
    q = np.exp(-head["Delta"] / 2)
    C = float(head["R1"] * q / (head["T"] * (1 - q)))
    target = DELTA3 * (1.001 if kw.get("mutate") == "period" else 1)
    M, lam = AT.half_map((J, C, S))
    D = float(-2 * np.log(lam))
    off = float(np.abs(M - S).max())
    x = AT.cone_x(f, S, C)
    r = AT.evolve(f, S, C, stop_at=1, always=True, sample=1)
    out["amp3"] = max((q / (1 - q) / C - row[0]) * abs(row[2]) for row in r["record"])
    ok = abs(D - target) < 1e-6 and off < 1e-6 and abs(x - 1) < 1e-6
    print(f"{'pass' if ok else 'FAIL'}  solution 3, J {J}: C {C:.6f}, light cone at x {x:.7f} (bar 1 +- 1e-6), max |M(S) - S| {off:.1e} "
          f"(bar 1e-6), Delta {D:.9f} against {target:.9f} stored ({D - target:+.1e}, bar 1e-6), largest phi {np.abs(S).max():.5f}, "
          f"largest (T - u) |d phi/du| at the center {out['amp3']:.5f}", flush=True)
    if "run" in kw:
        z = AT.evolve(f, AT.data(kw["run"], f), stop_at=2, cutting=False)["zeros"][1]
        A = AT.OS.bary(f.x, f.bw, C * z["gap"] / np.exp(z["ls"]) * f.x) @ z["S"]
        d = float(np.abs(A - S).max() / np.abs(S).max())
        print(f"{'pass' if d < 1e-4 else 'FAIL'}  the state of a run at its second zero differs by {d:.1e} of the largest phi (bar 1e-4)")
        ok = ok and d < 1e-4
    with ProcessPoolExecutor(int(kw.get("procs", 3))) as ex:
        for modes in (AT.MODES, AT.MODES + 4, AT.MODES + 10):
            A = AT.jacobian(J, C, S, ex, modes)
            w, v = np.linalg.eig(A)
            order = np.argsort(-np.abs(w))
            w, v = w[order], v[:, order]
            print(f"  map on {modes} smooth functions: largest factors "
                  + " ".join(f"{e.real:.4g}" + (f"{e.imag:+.4g}i" if e.imag else "") for e in w[:8])
                  + " | rates " + " ".join(f"{2 * np.log(abs(e)) / DELTA3:.4f}" for e in w[:6]), flush=True)
            if modes == AT.MODES:
                V = AT.basis(f, modes)[0] @ v[:, :GROWING]
                out["mu3"] = w
                out["v3"] = np.array([V[:, i].real / V[np.abs(V[:, i].real).argmax(), i].real for i in range(GROWING)])
                # how nearly the first two are eigenvectors of the map on the whole grid
                for i in range(2):
                    e = w[i]
                    u = V[:, i] / np.abs(V[:, i]).max()
                    Mu = sum(k * AT.half_map((J, C, S + 1e-30j * g))[0].imag / 1e-30 for k, g in ((1, u.real), (1j, u.imag)))
                    print(f"    mode {i + 1}: factor {e.real:.5g}{e.imag:+.3g}i, |DM v - factor v| / |factor v| on the grid "
                          f"{np.abs(Mu - e * u).max() / np.abs(e * u).max():.1e}", flush=True)
            elif modes == AT.MODES + 4:
                out["mu3_more"], out["vec3"] = w, v
    out["S3"], out["C3"], out["x3"], out["D3"] = S, C, x, D
    np.savez(kw["out"], **out)
    return 0 if ok else 1


''' + s[b:]

s = s.replace('''    tau0 = float(kw["tau0"]) if "tau0" in kw else 53 * (2 * np.pi / s.f.w) / 256
    r, phi, R1, x1, c1 = cone_of(s, steps, tau0=tau0)
    delta = float(2 * np.pi / s.f.w)
''', '''    delta = float(2 * np.pi / s.f.w)
    tau0 = float(kw["tau0"]) if "tau0" in kw else 53 * delta / 256
    more = ""
    if "zero" in kw:
        tau0 = central_zero(s, delta)
        # the central proper time left at the cone's start, in the units of r
        more = f"# T {1 / float(s.X(s.back(np.array([s.f.w * tau0 + s.shift])))[0])!r}\\n"
    r, phi, R1, x1, c1 = cone_of(s, steps, tau0=tau0)
''')
s = s.replace('''        h.write(f"# R1 {R1!r}\\n# state''', '''        h.write(f"# R1 {R1!r}\\n{more}# Delta {delta!r}\\n# state''')
s = s.replace('''D {D:g} M {int(z['M'])} J {int(z['J'])} Delta {delta!r} tau0 {tau0!r}''', '''D {D:g} M {int(z['M'])} J {int(z['J'])} tau0 {tau0!r}''')
s = s.replace('''def cone(kw):''', '''def central_zero(s, delta):
    """the first tau in [0, delta) at which d phi/du at the center, that is p/x at x = 0, changes sign"""
    ts = np.linspace(0, delta, 65)
    v = [s.at(t, 0.0)[0] for t in ts]
    a, b, va = next((a, b, va) for a, b, va, vb in zip(ts, ts[1:], v, v[1:]) if va * vb < 0)
    for _ in range(52):
        m = (a + b) / 2
        vm = s.at(m, 0.0)[0]
        a, b, va = (m, b, vm) if vm * va > 0 else (a, m, va)
    return float(a)


def cone(kw):''')
s = s.replace('''def read_cone(path):''', '''def read_head(path):
    """the numbers of a cone file's header lines"""
    out = {}
    for line in open(path, encoding="utf-8"):
        t = line.split()
        if line.startswith("#") and len(t) == 3:
            out[t[1]] = float(t[2])
        elif not line.startswith("#"):
            return out
    return out


def read_cone(path):''')
s = s.replace("'refs12', 'J', 'zero', 'newton', 'procs',", "'refs12', 'J', 'zero', 'run', 'procs',")
s = s.replace('''    kw, A = AT.OS.args(argv)
    A = [v for v in A if not v.startswith('--')]
''', '''    kw, A = AT.OS.args(argv)
    A = [v for v in A if not v.startswith('--')]
    kw.update({v[2:]: '1' for v in argv if v.startswith('--') and '=' not in v})
''')
s = s.replace('''    aim_three.py cone  --state=FILE --out=FILE [--D=12] [--like=FILE] [--steps=2000] [--mutate=omega]''',
              '''    aim_three.py cone  --state=FILE --out=FILE [--D=12] [--like=FILE] [--steps=2000] [--zero] [--mutate=omega]''')
s = s.replace('''                                      (phi(r) of a series solution on an outgoing null cone, out to its end point's past light cone)''',
              '''                                      (phi(r) of a series solution on an outgoing null cone, out to its end point's past light cone;
                                      --zero: the cone that starts at a zero of d phi/du at the center)''')
s = s.replace('''    aim_three.py refs  --cone=FILE --refs12=FILE --out=FILE [--J=80] [--zero=0] [--newton=6] [--procs=3] [--mutate=period]
                                      (the state of solution 3 at a zero and its half-echo map, stored beside solutions 1 and 2)''',
              '''    aim_three.py refs  --cone=FILE --refs12=FILE --out=FILE [--J=80] [--run=CONE] [--procs=3] [--mutate=period]
                                      (the state of solution 3 at a zero (from cone --zero) and its half-echo map, stored beside
                                      solutions 1 and 2)''')
open(p, 'w', encoding='utf-8', newline='').write(s)
