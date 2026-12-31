#!/usr/bin/env python3
"""draw_curve.py OUT.svg [GAP.csv]: rate x (D - 2) of solution 1's two-lobed shapes at every solved dimension; GAP.csv: D,class,re,im,change rows of the runs between 11 and 50"""
import csv, io, os, subprocess, sys
R = "~/Source/choptuik-large-d/"; sys.path.insert(0, R + "hp")
import data_graphs as G
low, mid, A, B = {}, {}, {}, {}
t = subprocess.run(["git", "-C", R, "show", "origin/wip/i1335-scalarw:solver/newmath/scalar_waves_cross.csv"], capture_output=True, text=True, check=True).stdout
for r in csv.DictReader(io.StringIO(t)):
    if r["l"] == "2" and r["grid"] == "base" and r["set"] == "m1": low[float(r["D"])] = float(r["re"])
for r in csv.DictReader(open(R + "solver/inner_conv/data/mode_scalar_grid.csv")):
    if r["l"] == "2" and r["stable"] == "yes" and r["method"] == "grid" and float(r["D"]) > 5.5: mid[float(r["D"])] = max(mid.get(float(r["D"]), -9), float(r["lambda_re"]))
for r in csv.DictReader(open(R + "solver/inner_conv/data/mode_scalar.csv")):
    if r["solution"] == "first" and r["l"] == "2" and float(r["lambda_re"]) > -0.5:
        d = A if r["class"] == "even" else B; d[float(r["D"])] = max(d.get(float(r["D"]), -9), float(r["lambda_re"]))
for r in csv.DictReader(open(R + "solver/inner_conv/data/mode_scalar_grid.csv")):
    if r["l"] == "2" and r["method"] == "series" and float(r["lambda_re"]) > -0.5 and abs(float(r["lambda_im"])) < 1e-2:
        d = A if r["class"] == "even" else B; d[float(r["D"])] = max(d.get(float(r["D"]), -9), float(r["lambda_re"]))
gap = [(float(r["D"]), float(r["re"]), float(r["im"])) for r in csv.DictReader(open(sys.argv[2]))] if len(sys.argv) > 2 else []
svg = G.Svg(860, surface="#ffffff")
y = G.caption(svg, 16, 26, "Is it one curve? The two-lobed shape from 3.5 to 10,000 dimensions", "Growth rate times (dimensions - 2). Above zero the shape grows, below zero it dies away. A flat stretch means the rate falls like 1/(D - 2).")
t0, H = y + 26, 400; lx = lambda d: d - 3
X, Y = G.axes(svg, 78, t0, 740, H, (0.42, 14000, "log"), (-7, 1.2), "dimensions D (spread out near four)", "rate x (D - 2)", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
for d, lab in ((3.5, "3.5"), (4, "4"), (5, "5"), (6, "6"), (10, "10"), (20, "20"), (60, "60"), (200, "200"), (1000, "1,000"), (10000, "10,000")):
    svg.text(X(lx(d)), t0 + H + 17, lab, size=11, fill=G.INK_SOFT, anchor="middle")
svg.line(X(0.42), Y(0), X(14000), Y(0), G.INK, 1.6); svg.line(X(1), t0, X(1), t0 + H, G.INK_SOFT, 1.2)
def curve(d, col, r=5):
    p = sorted((a, b * (a - 2)) for a, b in d.items())
    svg.add(f'<polyline fill="none" stroke="{col}" stroke-width="2" points="' + " ".join(f"{X(lx(a)):.1f},{Y(b):.1f}" for a, b in p) + '"/>')
    for a, b in p: svg.add(f'<circle cx="{X(lx(a)):.1f}" cy="{Y(b):.1f}" r="{r}" fill="{col}"><title>D {a:g}: {b:+.3f}</title></circle>')
    return p
O, GR, BL, PU, YE = G.SERIES[1], G.SERIES[2], G.SERIES[0], G.SERIES[6], G.SERIES[3]
for n, d, c in (("low", low, O), ("mid", mid, GR), ("B", B, BL), ("A", A, PU)): print(n, [(round(a, 2), round(b, 3)) for a, b in curve(d, c)])
for D, re, im in gap:
    svg.add(f'<circle cx="{X(lx(D)):.1f}" cy="{Y(re * (D - 2)):.1f}" r="5" fill="{YE}"><title>D {D:g}: {re * (D - 2):+.3f}, swing {im:.3f}</title></circle>')
svg.text(X(1) + 10, Y(0.55), "four dimensions", size=12, fill=G.INK)
svg.text(X(0.62) + 26, Y(-0.55) + 4, "swings", size=13, fill=O) if False else None
svg.text(X(1.5), Y(-0.45), "up to 10: swings back and forth", size=13, fill=GR)
svg.text(X(140), Y(-2.75), "60 up: just fades", size=13, fill=BL)
svg.text(X(110), Y(-5.6), "a second slow shape, also just fading", size=13, fill=PU)
if gap: svg.text(X(9), Y(-2.1), "new points", size=13, fill=YE)
else: svg.text(X(20), Y(-1.9), "10 to 55: being solved", size=12, fill=G.INK_SOFT, anchor="middle")
h = G.footnote(svg, ["solver/inner_conv/data/mode_scalar.csv, mode_scalar_grid.csv; solver/newmath/scalar_waves_cross.csv"], None, ["numerical evidence; points at 3.5 to 5 not reviewed" + ("; new points not reviewed" if gap else "")], t0 + H + 60, "https://github.com/nmoinvaz/choptuik-large-d")
open(sys.argv[1], "w").write(svg.finish(h))
