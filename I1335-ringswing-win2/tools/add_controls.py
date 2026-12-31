p = 'solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


# count: the end against the stored one
sub('''        check(f"{name} end", abs(Dend - Dtrue) < 2e-4, f"D_end {Dend:.6f} against the stored {Dtrue} (bar 2e-4)")''',
    '''        if MUT == "end":                                              # the control: the stored end moved
            Dtrue += 1e-3
        check(f"{name} end", abs(Dend - Dtrue) < 2e-4, f"D_end {Dend:.6f} against the stored {Dtrue} (bar 2e-4)")''')
# ends: harmonic m left out of the pulsing; the averaged end moved
sub('''def walk_end(sol, name, m, u1, fam, verbose=True):''', '''def walk_end(sol, name, m, u1, fam, verbose=True, keep=None):''')
sub('''    E = End(sol, fam)
    targets = [s ** (1 / 3) for s in SVALUES[1:]]''', '''    E = End(sol, fam, keep=keep)
    targets = [s ** (1 / 3) for s in SVALUES[1:]]''')
sub('''            E = End(sol, fam)
            r = E.solve(u, 1.0)''', '''            keep = [h for h in range(NH) if h != m] if MUT == "harmonic" and m else None     # the control: harmonic m of a left out
            E = End(sol, fam, keep=keep)
            r = E.solve(u, 1.0)''')
sub('''            got, _ = walk_end(sol, name, m, r[0], fam)''', '''            assert r is not None, "no end at s = 1"
            got, _ = walk_end(sol, name, m, r[0], fam, keep=keep)''')
sub('''                join = d1 - (d3 - d1) / (3 ** q - 1)''', '''                join = d1 - (d3 - d1) / (3 ** q - 1) + (1e-3 if MUT == "join" else 0.0)''')
# second: the static ring of another average
sub('''        check(f"{name} static rotation number", abs(q0["rot"] - r["omega"]) < 1e-6,''',
    '''        if MUT == "family":                                           # the control: the Hessian of another average
            r = center(Ham(mu, G, "inv2"))
        check(f"{name} static rotation number", abs(q0["rot"] - r["omega"]) < 1e-6,''')
# means: the wrong average
sub('''        check(f"{name} rho^-2 average against swings.txt", abs(out[-1] - swings[name]) < 0.01, f"{out[-1]:.4f} against {swings[name]}")''',
    '''        got = out[-2] if MUT == "swap" else out[-1]                    # the control: the mean of 1 / rho
        check(f"{name} rho^-2 average against swings.txt", abs(got - swings[name]) < 0.01, f"{got:.4f} against {swings[name]}")''')
# blind: a wrong start of the fold, and a fold put too high
sub('''    rows.append(["fold", "", 0.0, D0, u[0], u[1], "", 2.0, ""])''', '''    rows.append(["fold", "", 0.0, D0, u[0], u[1], "", 2.0, ""])
    if MUT == "guess":                                                # the control: the walk starts away from the fold
        u = u + np.array([0.2, 0.0, 0.0])''')
sub('''    near = Df - 0.0005; first = None''', '''    if MUT == "rings":                                                # the control: the fold taken 0.01 too high
        Df += 0.01
    near = Df - 0.0005; first = None''')
sub('''    assert first, "no ring just below the fold"
''', '''    if not first:
        check(f"solution {k} both rings followed down to D {Dt:g}", False, "no ring just below the fold")
        finish()
''')
# planted: kappa
sub('''    check("normal form kappa against orbit periods",''', '''    if MUT == "kappa":
        nf["kappa"] *= 1.01
    check("normal form kappa against orbit periods",''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
