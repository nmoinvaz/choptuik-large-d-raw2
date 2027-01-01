p = 'solver/matter/aim_three.py'
s = open(p, encoding='utf-8', newline='').read()

def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)

sub('''    J = int(kw.get("J", 80))
    f = AT._flow(J)
    out = dict''', '''    J, sol = int(kw.get("J", 80)), int(kw.get("sol", 3))
    f = AT._flow(J)
    out = dict''')
sub('''    target = DELTA3 * (1.001 if kw.get("mutate") == "period" else 1)
''', '''    target = AT.DELTA[sol] * (1.001 if kw.get("mutate") == "period" else 1)
    planted = None
    if sol < 3:
        # the state aim_tune.refs stored, on its wider domain, against this one: a check of this route on a known state
        A = AT.OS.bary(f.x, f.bw, C / float(out[f"C{sol}"]) * f.x) @ out[f"S{sol}"]
        planted = float(np.abs(A - S).max() / np.abs(S).max())
''')
sub('''    out["amp3"] = max(''', '''    out[f"amp{sol}"] = max(''')
sub('''    print(f"{'pass' if ok else 'FAIL'}  solution 3, J {J}: C''', '''    print(f"{'pass' if ok else 'FAIL'}  solution {sol}, J {J}: C''')
sub('''f"largest (T - u) |d phi/du| at the center {out['amp3']:.5f}", flush=True)''',
    '''f"largest (T - u) |d phi/du| at the center {out[f'amp{sol}']:.5f}", flush=True)
    if planted is not None:
        print(f"{'pass' if planted < 1e-4 else 'FAIL'}  differs from the stored state of solution {sol} by {planted:.1e} of the largest "
              f"phi (bar 1e-4)")
        ok = ok and planted < 1e-4''')
sub('''+ " | rates " + " ".join(f"{2 * np.log(abs(e)) / DELTA3:.4f}" for e in w[:6]), flush=True)''',
    '''+ " | rates " + " ".join(f"{2 * np.log(abs(e)) / AT.DELTA[sol]:.4f}" for e in w[:6]), flush=True)''')
sub('''                out["mu3"] = w
                out["v3"] = np.array([V[:, i].real / V[np.abs(V[:, i].real).argmax(), i].real for i in range(GROWING)])''',
    '''                out[f"mu{sol}"] = w
                out[f"v{sol}"] = np.array([V[:, i].real / V[np.abs(V[:, i].real).argmax(), i].real for i in range(2 * sol - 1)])''')
sub('''                for i in range(2):''', '''                for i in range(min(2 * sol - 1, 2)):''')
sub('''                out["mu3_more"], out["vec3"] = w, v
    out["S3"], out["C3"], out["x3"], out["D3"] = S, C, x, D
    np.savez''', '''                out[f"mu{sol}_more"], out[f"vec{sol}"] = w, v
    out[f"S{sol}"], out[f"C{sol}"], out[f"x{sol}"], out[f"D{sol}"] = S, C, x, D
    np.savez''')
sub('''    """solution 3's state at a zero''', '''    """--sol's (3) state at a zero''')
sub('''SOLS = (1, 2, 3)
GROWING = 5                             # solution n has 2n - 1 growing modes
''', '''''')
sub("'refs12', 'J', 'zero', 'run', 'procs',", "'refs12', 'J', 'zero', 'run', 'sol', 'procs',")
sub('''    aim_three.py refs  --cone=FILE --refs12=FILE --out=FILE [--J=80] [--run=CONE] [--procs=3] [--mutate=period]''',
    '''    aim_three.py refs  --cone=FILE --refs12=FILE --out=FILE [--J=80] [--run=CONE] [--sol=3] [--procs=3] [--mutate=period]''')
sub('''                                      solutions 1 and 2)''', '''                                      solutions 1 and 2; --sol=1 or 2 is the planted test of this route, against the stored state)''')
open(p, 'w', encoding='utf-8', newline='').write(s)
