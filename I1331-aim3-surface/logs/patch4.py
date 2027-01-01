p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('''def border(kw):
    """aim_tune.border''', '''def series_start(cone, deg=DEG, scale=1.0):
    """aim_tune.start for solution 3 from the series' data at a zero (a cone --zero file; scale: the cone's radius times this)"""
    A, R1 = read_cone(cone)
    R1 *= scale

    def start(R, f, sol, mode, eps, margin):
        F = state_out(f, A, R1, margin)
        if eps:
            F = F + eps * np.abs(R[f"S{sol}"]).max() * mode_out(f, R, sol, mode, margin, deg)
        return F - F[0]
    return start


def border(kw):
    """aim_tune.border''')
sub('''    A, R1 = read_cone(kw["cone"])
    if kw.get("mutate") == "radius":
        R1 *= 1.001
    margin, deg = float(kw["margin"]), int(kw.get("deg", DEG))
    R = np.load(kw["refs"])
    g = AT._flow(int(R["J"]))
    H = state_out(g, A, R1, margin)
''', '''    margin = float(kw["margin"])
    start = series_start(kw["cone"], int(kw.get("deg", DEG)), 1.001 if kw.get("mutate") == "radius" else 1.0)
    R = np.load(kw["refs"])
    g = AT._flow(int(R["J"]))
    H = start(R, g, 3, 1, 0.0, margin)
''')
sub('''        return 1

    def start(R, f, sol, mode, eps, margin):
        F = state_out(f, A, R1, margin)
        if eps:
            F = F + eps * np.abs(R[f"S{sol}"]).max() * mode_out(f, R, sol, mode, margin, deg)
        return F - F[0]

    AT.start = start''', '''        return 1
    AT.start = start''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
