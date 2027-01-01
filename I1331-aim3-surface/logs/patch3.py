p = 'aim_three.py'
s = open(p, encoding='utf-8').read()


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


sub('r, phi, R1, x1, c1 = cone_of(s, steps, tau0=tau0)', 'r, phi, R1, x1, c1 = cone_of(s, steps, xe=float(kw.get("xe", 1.01)), tau0=tau0)')

sub('''def write_csv(path, rows):''', '''def state_out(f, A, R1, margin):
    """the series' data at a zero (a cone --zero file) on a domain that passes the past light cone by the factor margin"""
    if margin * R1 > A[0][-1] * (1 + 1e-12):
        raise SystemExit(f"the cone file ends at {A[0][-1] / R1:.3f} R1, before the margin {margin}: make it with cone --xe")
    H = AT.OS.at(A, A[1], margin * R1 * f.x)
    H = H - H[0]
    return np.sign(f.D20 @ H) * H


def mode_out(f, R, sol, mode, margin, deg):
    """growing mode number mode of the reference, beyond the light cone too, as its least-squares polynomial of degree deg"""
    g = AT._flow(int(R["J"]))
    c = np.polynomial.chebyshev.chebfit(2 * g.x / float(R[f"x{sol}"]) - 1, R[f"v{sol}"][mode - 1], deg)
    return np.polynomial.chebyshev.chebval(2 * margin * f.x - 1, c)


def border(kw):
    """aim_tune.border with solution 3's start made from the series: the state inside the past light cone and beyond it is the
    series' own (--cone), the mode a polynomial of degree --deg (12).  aim_tune.start's rational continuation of the state is off
    by 1e-3 at 1.4 times the cone, and with its margin of 1.6 the data collapse outside the cone (notes/AIM_THREE.md).  Exits 1
    before the run when the start differs from the reference inside the cone (--mutate=radius: the cone's radius off by 1e-3)."""
    kw = dict(kw, margin=kw.get("margin", str(MARGIN3)), sol="3")
    A, R1 = read_cone(kw["cone"])
    if kw.get("mutate") == "radius":
        R1 *= 1.001
    margin, deg = float(kw["margin"]), int(kw.get("deg", DEG))
    R = np.load(kw["refs"])
    g = AT._flow(int(R["J"]))
    H = state_out(g, A, R1, margin)
    back = AT.OS.bary(g.x, g.bw, g.x / margin) @ H
    off = float(np.abs(back - R["S3"]).max() / np.abs(R["S3"]).max())
    print(f"{'pass' if off < 1e-6 else 'FAIL'}  the start inside the light cone differs from the reference state by {off:.1e} (bar 1e-6)")
    if not off < 1e-6:
        return 1

    def start(R, f, sol, mode, eps, margin):
        F = state_out(f, A, R1, margin)
        if eps:
            F = F + eps * np.abs(R[f"S{sol}"]).max() * mode_out(f, R, sol, mode, margin, deg)
        return F - F[0]

    AT.start = start
    return AT.border(kw)


def write_csv(path, rows):''')

sub('''DELTA3 = 3.396245950236                 # hp/data/points_series_low.csv, solution 3 at D 12
''', '''DELTA3 = 3.396245950236                 # hp/data/points_series_low.csv, solution 3 at D 12
MARGIN3 = 1.2                           # how far past solution 3's light cone the start data reaches
DEG = 12                                # of the mode's polynomial: off by 1e-5 inside the cone, no larger outside it to 1.2
''')

sub("""             'dir', 'field', 'data'}""", """             'dir', 'field', 'data', 'xe', 'name', 'mode', 'eps', 'dd', 'mid', 'width', 'step', 'cut', 'bh', 'tol', 'aim', 'margin', 'deg'}""")
sub('''"refs": refs, "table": table}''', '''"refs": refs, "table": table, "border": border}''')
sub('''The runs themselves are `aim_tune.py border --sol=3 --refs=REFS3`.  A --state file''', '''    aim_three.py border --cone=FILE --refs=REFS3 --name=NAME --out=DIR --mode=M --eps=E --J=J [--margin=1.2] [--deg=12]
                                      (the runs: aim_tune.border with solution 3's start from the series; cone --zero --xe=1.4)

A --state file''')
sub('[--zero] [--mutate=omega]', '[--zero] [--xe=1.01] [--mutate=omega]')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
