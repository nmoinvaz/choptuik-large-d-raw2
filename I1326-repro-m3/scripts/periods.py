import csv, math, sys
from data_graphs import *
rows = list(csv.DictReader(open(sys.argv[1])))
W = 760; s = Svg(W); x, y, w, h = 86, 74, 620, 330
caption(s, 16, 24, "Solutions 2 and 3 solved again from their published Fourier coefficients",
        "Filled: converged. Ring: did not converge. N is the number of points in radius. Solution 4 did not converge. The file prints 10 decimals.")
xm, ym = axes(s, x, y, w, h, (96, 264), (1e-13, 1e-1, "log"), "grid points N in radius", "|period found - period in the file|",
              lambda v: f"{v:g}", lambda v: f"1e{round(math.log10(v))}" if abs(math.log10(v) - round(math.log10(v))) < 1e-6 else "")
colors = {"2": SERIES[0], "3": SERIES[1], "2f": SERIES[2]}; shapes = {"2": "circle", "3": "square", "2f": "diamond"}
names = {"2": "solution 2, double-double", "2f": "solution 2, float64 only", "3": "solution 3"}
key = lambda r: "2f" if r["solution"] == "2" and r["residual_in"] == "f64" else r["solution"]
seen = set()
for r in rows:
    if r["shift"] != "1": continue
    k, n, e = key(r), int(r["n"]), abs(float(r["minus_file"]))
    how = (r["start"], r["cuts"], r["dd_cuts"])
    px, py = xm(n), ym(max(e, 1.1e-13))
    title = f"{names[k]}, N {n}, {r['start']}, cuts {r['cuts'] or 'none'}: error {e:.2e}"
    if r["converged"] == "yes": marker(s, shapes[k], px, py, colors[k], title)
    else: s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="none" stroke="{colors[k]}" stroke-width="2"><title>{esc(title)}</title></circle>')
for k in ("2f", "2", "3"):
    best = {}
    for r in rows:
        if key(r) == k and r["shift"] == "1" and r["converged"] == "yes": best[int(r["n"])] = abs(float(r["minus_file"]))
    pts = sorted(best.items())
    for (a, b), (c, d) in zip(pts, pts[1:]): s.line(xm(a), ym(max(b, 1.1e-13)), xm(c), ym(max(d, 1.1e-13)), colors[k], 1.5)
s.line(x, ym(1e-7), x + w, ym(1e-7), INK_SOFT); s.text(x + w - 4, ym(1e-7) - 5, "the script's pass line, 1e-7", size=10, anchor="end")
legend(s, x + w, y - 10, [(names[k], colors[k]) for k in ("2", "2f", "3")])
better_hint(s, x, y, w, h, "right", reverse=True)
H = footnote(s, ["solver/newmath/restart_periods.csv", "a second program's multiple shooting, float64 or double-double residual"], host_specs(), [], y + h + 48, "https://github.com/nmoinvaz/choptuik-large-d")
open(sys.argv[2], "w").write(s.finish(H))
for r in rows: print(r["solution"], r["n"], r["shift"], r["start"], "cuts=" + r["cuts"], r["converged"], r["period"], r["minus_file"])
