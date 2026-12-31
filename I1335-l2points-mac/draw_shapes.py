#!/usr/bin/env python3
"""draw_shapes.py OUT.svg: the two slow two-lobed shapes of solution 1 over the whole range, rate x (D - 2); gap points only where the grids Nx 22 and 26 agree within 5 % and the l = 1 rate on Nx 26 (else 22) is within 0.01 of 1"""
import csv, io, os, subprocess, sys
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); R = "~/Source/choptuik-large-d/"; sys.path.insert(0, R + "hp")
import data_graphs as G
import track as T
L1 = {}
for r in T.load(1):
    if r["class"] == "even" and abs(r["re"] - 1) < 0.2 and r["im"] < 0.05: L1.setdefault((r["D"], r["Nx"]), []).append(abs(r["re"] - 1))
l1 = {k: min(v) for k, v in L1.items()}
def ok1(D):
    near = sorted({d for d, n in l1}, key=lambda d: abs(d - D))
    lo = [d for d in near if d <= D]; hi = [d for d in near if d >= D]
    return all(min(l1.get((d, 26.0), 9), l1.get((d, 22.0), 9)) < 0.01 for d in (lo[:1] + hi[:1])) and bool(lo) and bool(hi)
one, two, par = {}, {}, {}
def agree(a, b): return abs(a - b) < 0.05 * abs(a)
for D in sorted({r["D"] for r in T.R}):
    g = {}
    for Nx in (22.0, 26.0):
        e, o = T.pick(D, Nx, "even"), T.pick(D, Nx, "odd")
        if not e or not o: continue
        w = e[0]["omega"]; real = T.uniq([(r["re"], r["im"]) for r in o if r["im"] < 0.02 * w]); sw = T.uniq([(r["re"], r["im"]) for r in e if 0.02 * w < r["im"] < 0.6 * w]); op = T.uniq([(r["re"], r["im"]) for r in o if 0.02 * w <= r["im"] < 0.3 * w])
        g[Nx] = (real, sw, op)
    if len(g) < 2: print("one grid only", D); continue
    a, b = g[22.0], g[26.0]; c = ok1(D)
    if a[1] and b[1] and agree(a[1][0][0], b[1][0][0]) and c: one[D] = b[1][0]
    if a[0] and b[0] and agree(a[0][0][0], b[0][0][0]) and c: two[D] = b[0][0]
    if not a[0] and a[2] and b[2] and agree(a[2][0][0], b[2][0][0]) and c: two[D] = b[2][0]
    if len(a[0]) > 1 and len(b[0]) > 1 and agree(a[0][1][0], b[0][1][0]) and c: par[D] = b[0][1]
    print(f"D {D:.3f} check {c} l1 {l1.get((D, 26.0), l1.get((D, 22.0)))} one {one.get(D)} two {two.get(D)} partner {par.get(D)}")
t = subprocess.run(["git", "-C", R, "show", "origin/wip/i1335-scalarw:solver/newmath/scalar_waves_cross.csv"], capture_output=True, text=True, check=True).stdout
for r in csv.DictReader(io.StringIO(t)):
    if r["l"] == "2" and r["grid"] == "base" and r["set"] == "m1": one[float(r["D"])] = (float(r["re"]), float(r["im_folded"]))
six = []
for r in csv.DictReader(open(R + "solver/inner_conv/data/mode_scalar_grid.csv")):
    if r["l"] != "2" or r["stable"] != "yes" or r["method"] != "grid": continue
    D, v = float(r["D"]), (float(r["lambda_re"]), float(r["lambda_im"]))
    if D == 6 and r["class"] == "odd" and abs(v[1]) < 1e-3: six.append(v)
    elif r["class"] == "even" and D != 6: (one if r["rank"] == "1" else two).setdefault(D, v)
    elif r["class"] == "even" and r["rank"] == "1": two[D] = v
A, B = {}, {}
for f in ("mode_scalar.csv", "mode_scalar_grid.csv"):
    for r in csv.DictReader(open(R + "solver/inner_conv/data/" + f)):
        if r["l"] != "2" or r.get("solution", "first") != "first" or r.get("method", "series") != "series" or float(r["lambda_re"]) < -0.5 or abs(float(r["lambda_im"])) > 1e-2: continue
        d = A if r["class"] == "even" else B; D = float(r["D"]); d[D] = max(d.get(D, (-9, 0)), (float(r["lambda_re"]), 0.0))
svg = G.Svg(860, surface="#ffffff"); lx = lambda d: d - 3
y = G.caption(svg, 16, 26, "The shapes don't disappear, they change: two slow shapes from 3.5 to 10,000 dimensions", "Growth rate times (dimensions - 2). Full dots only fade. Open dots also swing back and forth.")
t0, H = y + 26, 440
X, Y = G.axes(svg, 78, t0, 740, H, (0.42, 14000, "log"), (-9.4, 1.2), "dimensions D (spread out near four)", "rate x (D - 2)", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
for d, lab in ((3.5, "3.5"), (4, "4"), (5, "5"), (6, "6"), (8, "8"), (12, "12"), (20, "20"), (55, "55"), (200, "200"), (1000, "1,000"), (10000, "10,000")): svg.text(X(lx(d)), t0 + H + 17, lab, size=11, fill=G.INK_SOFT, anchor="middle")
svg.line(X(0.42), Y(0), X(14000), Y(0), G.INK, 1.6); svg.line(X(1), t0, X(1), t0 + H, G.INK_SOFT, 1.2)
O, BL, PU, GY = G.SERIES[1], G.SERIES[0], G.SERIES[6], G.SERIES[9]
def dots(p, col, line=True):
    q = sorted((D, v[0] * (D - 2), abs(v[1]) > 1e-3) for D, v in p)
    if line: svg.add(f'<polyline fill="none" stroke="{col}" stroke-width="2" points="' + " ".join(f"{X(lx(a)):.1f},{Y(b):.1f}" for a, b, s in q) + '"/>')
    for a, b, s in q: svg.add(f'<circle cx="{X(lx(a)):.1f}" cy="{Y(b):.1f}" r="{4.6 if s else 5}" fill="{G.SURFACE if s else col}" stroke="{col}" stroke-width="{2.2 if s else 0}"><title>D {a:g}: {b:+.3f}</title></circle>')
    return q
mean6 = [(6.0, (sum(v[0] for v in six) / 2, 0.0))]
svg.add(f'<polyline fill="none" stroke="{O}" stroke-width="2" points="' + " ".join(f"{X(lx(D)):.1f},{Y(v[0] * (D - 2)):.1f}" for D, v in sorted(list(one.items()) + mean6)) + '"/>')
dots(one.items(), O, False); dots([(6.0, v) for v in six], O, False)
q = dots(two.items(), BL); r_ = dots(B.items(), BL); dots(A.items(), PU); dots([(D, v) for D, v in par.items() if v[0] * (D - 2) > -9.3], GY)
print("blue", [(round(a, 2), round(b, 2), s) for a, b, s in q], r_[0]); print("orange", [(D, round(v[0] * (D - 2), 2)) for D, v in sorted(one.items())])
svg.text(X(1) + 9, Y(0.55), "four dimensions", size=12, fill=G.INK)
svg.text(X(2.2) + 24, Y(-0.95), "orange: grows below 3.97", size=13, fill=O)
svg.text(X(130), Y(-2.65), "blue: level from 10,000 down to 55, and again at 19", size=13, fill=BL)
svg.text(X(95), Y(-5.9), "purple: orange heads this way, not settled", size=13, fill=PU)
svg.text(X(12.2), Y(-8.7), "near 11.7 blue meets this one, and both start to swing", size=12, fill=G.INK_SOFT)
h = G.footnote(svg, ["mode_scalar.csv, mode_scalar_grid.csv (solver/inner_conv/data), scalar_waves_cross.csv, runs of 30 Dec 2026"], None, ["numerical evidence, points up to 5 and from 11 to 19 not reviewed; 20 to 55 needs more digits"], t0 + H + 60, "https://github.com/nmoinvaz/choptuik-large-d")
open(sys.argv[1], "w").write(svg.finish(h))
