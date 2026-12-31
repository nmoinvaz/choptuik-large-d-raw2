p = 'axi_critical.py'
s = open(p, encoding='utf-8').read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
a = s.index('    python3 axi_critical.py fit BISECT.csv')
b = s.index('Tables kept in the repository:')
s = s[:a] + '''    python3 axi_critical.py ends BIN BISECT.csv EXTREMA.csv -- run options of axi_collapse
    python3 axi_critical.py fit BISECT.csv POINTS.csv EXTREMA.csv FIT.csv [--check] [--mutate=extrema|pstar]

`points` runs amplitudes spaced evenly in ln(p* - p) below the threshold that BISECT.csv brackets (axi_bisect.py).
`ends` repeats the two runs that bracket it, keeping every step, and lists the maxima and minima of the central
field.  `fit` reads the echo period from the spacing of those extrema, Delta = 2 ln(d_k / d_k+1), and the exponent
from -ln max|d psi/dr at the center| = A + gamma ln(p* - p) + a sine of period Delta / (2 gamma), which is half the
logarithm of the largest central curvature.  Extrema are used and not zeros because the massless field may carry a
constant, which the data fix and which moves successive zeros alternately one way and the other; `center_offset`
is that constant.  `fit` exits 1 with a FAIL line unless Delta is within 1 % of 3.445452402 over two echoes and
gamma within 0.01 of 0.374.  --mutate=extrema drops every other extremum and --mutate=pstar moves p* by 1e-5 of
itself; both must fail.

''' + s[b:]
sub('''solver/matter/data/axi_round_bisect.csv, solver/matter/data/axi_round_points.csv and
solver/matter/data/axi_round_fit.csv.''', '''solver/matter/data/axi_round_bisect.csv, solver/matter/data/axi_round_points.csv,
solver/matter/data/axi_round_extrema.csv and solver/matter/data/axi_round_fit.csv.''')
sub('''import os
import sys
''', '''import os
import subprocess
import sys
import tempfile
''')
a = s.index('def fit(argv, mutate):')
s = s[:a] + '''def extrema(path):
    """Maxima and minima of the central field in a history file: where its slope changes sign, |psi| > 0.05."""
    d = np.loadtxt(path, delimiter=",", skiprows=1, usecols=(0, 4))
    u, psi = d[:, 0], d[:, 1]
    mid = 0.5 * (u[1:] + u[:-1])
    slope = np.diff(psi) / np.diff(u)
    found = []
    for i in range(1, len(slope)):
        if (slope[i] > 0) != (slope[i - 1] > 0) and abs(psi[i]) > 0.05:
            at = mid[i - 1] - slope[i - 1] * (mid[i] - mid[i - 1]) / (slope[i] - slope[i - 1])
            found.append((float(at), float(psi[i])))
    return found


def ends(argv, opts):
    binary, bisect, out = argv[:3]
    with tempfile.TemporaryDirectory() as tmp, open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\\n")
        w.writerow(["side", "p", "k", "u", "psi0"])
        for side, p in zip(("below", "above"), threshold(rows_of(bisect))):
            history = os.path.join(tmp, side + ".csv")
            subprocess.run([binary, "run", "--p", repr(p), "--every", "1", "--history", history, *opts],
                           capture_output=True, check=True)
            found = extrema(history)
            w.writerows([side, repr(p), k + 1, f"{u:.12f}", f"{v:.9f}"] for k, (u, v) in enumerate(found))
            print(f"{side}: {len(found)} extrema")
    return 0


''' + s[a:]
sub('''    bisect, pts, out = argv[:3]''', '''    bisect, pts, extreme, out = argv[:4]''')
a = s.index('    # zeros shared by the closest run on each side')
b = s.index('    data = [(math.log(pstar - float(r["p"])), -math.log(float(r["tmax"]))) for r in rows_of(pts)')
s = s[:a] + '''    # extrema shared by the closest run on each side: beyond them the two part and the solution is not critical
    side = {name: [(float(r["u"]), float(r["psi0"])) for r in rows_of(extreme) if r["side"] == name]
            for name in ("below", "above")}
    shared = []
    for k, (x, y) in enumerate(zip(side["below"], side["above"])):
        gap = x[0] - (side["below"][k - 1][0] if k else 0.0)
        if abs(x[0] - y[0]) > 0.01 * gap:
            break
        shared.append((0.5 * (x[0] + y[0]), 0.5 * (x[1] + y[1])))
    if mutate == "extrema":
        shared = shared[::2]
    u = [e[0] for e in shared]
    d = np.diff(u)
    deltas = 2 * np.log(d[:-1] / d[1:])
    for k, (at, value) in enumerate(shared):
        note(f"extremum_{k + 1}", at)
        note(f"psi_at_extremum_{k + 1}", value)
    for k, v in enumerate(deltas):
        note(f"delta_from_extrema_{k + 1}", v)
    q = d[-1] / d[-2] if len(d) > 1 else float("nan")
    note("ustar", u[-1] + d[-1] * q / (1 - q) if len(d) > 1 else float("nan"))
    if len(shared) > 5:
        means = [0.5 * (a[1] + b[1]) for a, b in zip(shared[-4:], shared[-3:])]
        note("center_offset", float(np.mean(means)), 0.5 * (max(means) - min(means)))
    good = [bool(abs(v / DELTA - 1) < 0.01) for v in deltas]
    # two echoes: four half periods in a row, that is three consecutive values of Delta
    run_of = max((len(s) for s in "".join("y" if g else " " for g in good).split()), default=0)
    check("echo period over two echoes", run_of >= 3,
          f"{len(shared)} extrema, Delta from successive spacings " + " ".join(f"{v:.4f}" for v in deltas))

''' + s[b:]
sub('assert mutate in ("", "zeros", "pstar"), mutate', 'assert mutate in ("", "extrema", "pstar"), mutate')
sub('''    if sys.argv[1] == "points":
        cut = argv.index("--")
        return points(argv[:cut], argv[cut + 1:])''', '''    if sys.argv[1] in ("points", "ends"):
        cut = argv.index("--")
        return {"points": points, "ends": ends}[sys.argv[1]](argv[:cut], argv[cut + 1:])''')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
