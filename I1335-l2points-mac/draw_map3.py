#!/usr/bin/env python3
"""draw_map.py OUT.svg: the two slow two-lobed shapes of solution 1 followed in D: rate x (D - 2) and the turn per half echo y (0: back the same after half an echo, 1: flipped). Points: time stepping below 5 (scalar_waves), grid program from 5.25 (fol/, grids agreeing within 5e-3 up to D 10, 5 % to 19), series from 55."""
import csv, glob, os, sys
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); R = "~/Source/choptuik-large-d/"; sys.path.insert(0, R + "hp")
import data_graphs as G
import track as T
OM = {}
for r in csv.DictReader(open(R + "hp/data/solutions_all_D.csv")):
    if r["solution"] == "1" and r["best"] == "1" and r["D"] != "inf": OM[float(r["D"])] = 6.283185307179586 / float(r["Delta"])
ks = sorted(OM)
def om(D):
    k = min(ks, key=lambda d: abs(d - D))
    if abs(k - D) < 1e-6: return OM[k]
    a = max(d for d in ks if d <= D); b = min(d for d in ks if d >= D); return OM[a] + (OM[b] - OM[a]) * (D - a) / (b - a)
pts = []          # D, re, y, source
for f in ("rates", "m2"):
    p = f"/tmp/claude-501/lt/sw_{f}.csv"
    if not os.path.exists(p): p = K + f"/sw_{f}.csv"
    for r in csv.DictReader(open(p)):
        if r["l"] == "2" and r["physical"] == "1" and r["converged"] == "1" and not r["mutate"]: pts.append((float(r["D"]), float(r["re"]), float(r["im_folded"]) / om(float(r["D"])), "t"))
for f in glob.glob(K + "/ts/*.csv"):
    for r in csv.DictReader(open(f)):
        if (r["physical"] == "1" or max(float(r["M_t"]), float(r["M_r"])) < 3e-3) and r["converged"] in ("1", "") and float(r["re"]) > -1.2 and float(r["D"]) not in (5.0, 5.5): pts.append((float(r["D"]), float(r["re"]), float(r["im_folded"]) / om(float(r["D"])), "t"))
for D in sorted({r["D"] for r in T.R}):
    if D < 5.2 or D > 19.5: continue
    Ns = sorted({r["Nx"] for r in T.R if r["D"] == D})[:2]; L = []
    for N in Ns:
        o = []
        for c in ("even", "odd"):
            for r in T.pick(D, N, c):
                y = r["im"] / r["omega"]; y = y if c == "even" else 1 - y; o.append((r["re"], y))
        L.append(o)
    for z in L[-1]:
        if z[0] > -1.25 and any(abs(z[0] - q[0]) < (0.012 if D < 10.5 else 0.05 * abs(z[0])) and abs(z[1] - q[1]) < 0.02 for q in L[0]): pts.append((D, z[0], z[1], "g"))
import mpread as MP
for D in sorted({k[0] for k in MP.R}):       # 160-bit rows: the known rate right to 0.5 % on both grids and the grids within 1 % / 0.01 turn
    Ns = sorted(k[2] for k in MP.R if k[0] == D and k[1] == 2 and any(abs(z[0] - 1) < 5e-3 and z[1] < 0.02 for z in MP.R.get((D, 1, k[2]), [])))
    if len(Ns) < 2: continue
    for a, b, w in MP.R[(D, 2, Ns[-1])]:
        if a > -0.65 and any(abs(a - q[0]) < max(0.01 * abs(a), 0.003) and abs(b - q[1]) / w < 0.01 for q in MP.R[(D, 2, Ns[0])]): pts.append((D, a, b / w, "m"))
XR = {}          # rows on grids that reach past the light cone (mpx/): (D, l, grid) -> [(re, |im|, omega)]
for f in glob.glob(K + "/mpx/l*_x1.[34]_*.csv"):
    for r in csv.DictReader(open(f)):
        if float(r["constraint"]) < 1e-3 and float(r["im"]) > -1e-9: XR.setdefault((round(float(r["D"]), 3), int(r["l"]), f.split("_x")[1][:3]), set()).add((round(float(r["re"]), 6), round(abs(float(r["im"])), 6), float(r["omega"])))
XOK = []
for D in sorted({k[0] for k in XR}):
    known = {g_: min((abs(z[0] - 1) + z[1] for z in XR.get((D, 1, g_), [(9, 9, 1)]))) for g_ in ("1.3", "1.4")}; XOK.append((D, known))
    good = [g_ for g_ in ("1.4", "1.3") if known[g_] < 1e-3 and (D, 2, g_) in XR]
    if not good: continue
    n_ = 0
    for a, b, w in XR[(D, 2, good[0])]:
        if a > -0.9 and all(any(abs(a - q[0]) < 3e-3 and abs(b - q[1]) / w < 5e-3 for q in XR[(D, 2, g_)]) for g_ in good[1:]): pts.append((D, a, b / w, "x")); n_ += 1
    print(f"D {D}: {len(good)} grid(s) with the known rate right, {n_} shapes", file=sys.stderr)
have = {round(z[0], 3) for z in pts if z[3] == "x"}; pts = [z for z in pts if z[3] in "tx" or round(z[0], 3) not in have]
ser = {"A": {}, "B": {}}
for f in ("mode_scalar.csv", "mode_scalar_grid.csv"):
    for r in csv.DictReader(open(R + "solver/inner_conv/data/" + f)):
        if r["l"] != "2" or r.get("solution", "first") != "first" or r.get("method", "series") != "series" or float(r["lambda_re"]) < -0.5 or abs(float(r["lambda_im"])) > 1e-2: continue
        k = "A" if r["class"] == "even" else "B"; D = float(r["D"]); ser[k][D] = max(ser[k].get(D, -9), float(r["lambda_re"]))
u = []
for z in sorted(pts):
    if all(abs(z[0] - q[0]) > 1e-6 or abs(z[1] - q[1]) > 2.5e-3 or abs(z[2] - q[2]) > 4e-3 for q in u): u.append(z)
REF = [(3.4, .237), (3.45, .11), (3.475, .05), (3.5, -.009), (3.6, -.218), (3.7, -.391), (3.8, -.533), (3.9, -.65), (4, -.747), (4.25, -.919), (4.5, -1.02), (4.75, -1.07), (5, -1.085), (5.5, -1.05), (6, -.984), (7, -.866), (8, -.784), (9, -.727), (10, -.686), (11, -.657), (12, -.54), (13, -.434), (14, -.371), (15, -.327), (17, -.273), (19, -.234), (23, -.182), (31, -.127), (33, -.1188), (36.1, -.1075), (40, -.0958), (52, -.0719), (55, -.068)]
def ref(D):
    k = max(i for i, q in enumerate(REF[:-1]) if q[0] <= D + 1e-9); (a, x), (b, y) = REF[k], REF[k + 1]; return x + (y - x) * (D - a) / (b - a)
def is_blue(D, re, y): return abs(re - ref(D)) < (0.05 if D < 11.5 else 0.012) and (D < 11.5 or y > 0.98)
blue = [z for z in u if is_blue(*z[:3])]; part = [z for z in u if z[0] > 11.5 and z[2] > 0.98 and not is_blue(*z[:3])]; orange = [z for z in u if z not in blue and z not in part and not (z[0] > 11.5 and z[2] > 0.5) and not (z[0] < 5.2 and z[1] < -0.45)]
part2 = [z for z in orange if z[0] > 32.5 and any(q[0] == z[0] and q[1] > z[1] for q in orange)]; orange = [z for z in orange if z not in part2]
orange += [(D, v, 0.0, "s") for D, v in sorted(ser["A"].items()) if D >= 55]; blue += [(D, v, 1.0, "s") for D, v in sorted(ser["B"].items()) if D >= 55]
if __name__ == "__main__":
    O, BL, PU, GY = G.SERIES[1], G.SERIES[0], G.SERIES[6], G.SERIES[9]
    for n, v in (("orange", orange), ("blue", blue), ("partner", part), ("orange partner", part2)): print(n, " ".join(f"{D:g}:{re:+.4f}/{y:.3f}" for D, re, y, s in v))
    svg_w = lambda q: 8 * len(q) + 12
    svg = G.Svg(860, surface="#ffffff"); lx = lambda d: d - 3
    y = G.caption(svg, 16, 26, "Solution 1 pushed out of round: two shapes, each one unbroken line", "Each color is one way to stretch and squeeze the round solution (dotted). Drawn over one echo, with the growth or fading taken out.")
    import cards
    yc = y + 30
    for x0, col, name, what, f in ((40, O, "orange", "at 19 dimensions: still swinging", "orange"), (318, O, "orange", "at 60: the same every half echo", "purple"), (596, BL, "blue", "at 19: flipped every half echo", "blue")):
        svg.text(x0, yc, name, size=15, fill=col, weight="600"); svg.text(x0 + svg_w(name), yc, what, size=12, fill=G.INK_SOFT); q = cards.load(K + f"/vec/{f}.npz")
        for j, lab in enumerate(("start", "\u00bc", "\u00bd echo", "\u00be", "1 echo")):
            cx, cy = x0 + 20 + 47 * j, yc + 42; svg.add(f'<circle cx="{cx}" cy="{cy}" r="16" fill="none" stroke="{G.INK_SOFT}" stroke-width="1" stroke-dasharray="2 3"/>'); cards.outline(svg, cx, cy, 16, q["f"](q["t0"] + q["T"] * j / 4), q["D"], col); svg.text(cx, yc + 82, lab, size=11, fill=G.INK_SOFT, anchor="middle")
    y = yc + 84
    t0, H = y + 44, 320; X, Y = G.axes(svg, 78, t0, 740, H, (0.36, 14000, "log"), (-15.5, 1.4), "dimensions D (spread out near four)", "growth rate x (D - 2)", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
    t1, H1 = t0 + H + 84, 190; X1, Y1 = G.axes(svg, 78, t1, 740, H1, (0.36, 14000, "log"), (-0.06, 1.06), "dimensions D (spread out near four)", "after half an echo", xfmt=lambda v: "", yfmt=lambda v: {0.0: "same", 0.5: "between", 1.0: "flipped"}.get(round(v, 2), ""))
    svg.text(78, t0 - 10, "How fast each shape grows (above zero) or fades (below). A to D are enlarged at the bottom.", size=13, fill=G.INK, weight="600"); svg.text(78, t1 - 10, "Half an echo later: is the shape back the same, or flipped (stretched where it was squeezed)?", size=13, fill=G.INK, weight="600")
    for d, lab in ((3.5, "3.5"), (4, "4"), (5, "5"), (6, "6"), (8, "8"), (12, "12"), (20, "20"), (55, "55"), (200, "200"), (1000, "1,000"), (10000, "10,000")): [svg.text(X1(lx(d)), q, lab, size=11, fill=G.INK_SOFT, anchor="middle") for q in (t0 + H + 17, t1 + H1 + 17)]
    for a, b, t in ((4.55, 5.2, "A"), (5.6, 6.4, "B"), (9, 16, "C"), (24, 44, "D")):
        for q, z in ((t0, H), (t1, H1)): svg.add(f'<rect x="{X(lx(a)):.1f}" y="{q}" width="{X(lx(b)) - X(lx(a)):.1f}" height="{z}" fill="{G.GRID}" fill-opacity="0.55"/>')
        svg.text((X(lx(a)) + X(lx(b))) / 2, t0 + 16, t, size=13, fill=G.INK_SOFT, anchor="middle", weight="600")
    svg.line(X(0.36), Y(0), X(14000), Y(0), G.INK, 1.6)
    def paths(v):
        """the points of one line, D by D, as polylines that fork where a pair has split into two"""
        by = {}
        for z in v: by.setdefault(z[0], []).append(z)
        Ds = sorted(by); out = []
        for d, e in zip(Ds, Ds[1:]):
            p_, q_ = sorted(by[d], key=lambda z: z[1])[-2:], sorted(by[e], key=lambda z: z[1])[-2:]
            out += list(zip(p_, q_)) if len(p_) == len(q_) else [(a, b) for a in p_ for b in q_]
        return out
    def dots(v, col, fx, fy, keep=lambda z: True, r=4.4):
        for a, b in paths([z for z in v if keep(z)]): svg.line(fx(a), fy(a), fx(b), fy(b), col, 1.6)
        for z in v:
            if keep(z): svg.add(f'<circle cx="{fx(z):.1f}" cy="{fy(z):.1f}" r="{r}" fill="{col}"><title>D {z[0]:g}: rate {z[1]:+.4f}, turn {z[2]:.3f}</title></circle>')
    def draw(v, col):
        dots(v, col, lambda z: X(lx(z[0])), lambda z: Y(z[1] * (z[0] - 2)), lambda z: z[1] * (z[0] - 2) > -15.5); dots(v, col, lambda z: X1(lx(z[0])), lambda z: Y1(z[2]))
    draw(part, GY); draw(part2, GY); draw(blue, BL); draw(orange, O)
    svg.text(X(4.6), Y(-1.75), "orange", size=13, fill=O); svg.text(X(110), Y(-2.6), "blue", size=13, fill=BL); svg.text(X(120), Y(-5.6), "orange", size=13, fill=O); svg.text(X(11.5), Y(-13.2), "gray: the fast half", size=12, fill=G.INK_SOFT, anchor="end"); svg.text(X(11.5), Y(-13.2) + 15, "after a split", size=12, fill=G.INK_SOFT, anchor="end")
    t2, H2 = t1 + H1 + 112, 180
    svg.text(16, t2 - 40, "The four enlarged spots: here a shape locks to the echo and splits into a slower and a faster one", size=13, fill=G.INK, weight="600")
    for x0, row, v, extra, col, lo, hi, a, b, t in ((78, 0, blue, [], BL, 4.55, 5.2, -1.125, -1.025, "A: blue is locked from 4.83 to 4.90"), (500, 0, orange, [], O, 5.6, 6.4, -0.53, -0.39, "B: orange is locked from 5.90 to 6.07"), (78, 1, blue, part, BL, 9, 16, -0.9, -0.28, "C: blue is locked for good from 11.7"), (500, 1, orange, part2, O, 24, 44, -0.8, -0.18, "D: orange is locked for good from about 32")):
        yy = t2 + row * (H2 + 84); svg.text(x0, yy - 12, t, size=13, fill=G.INK, weight="600"); XX, YY = G.axes(svg, x0, yy, 318, H2, (lo, hi), (a, b), "dimensions D", "growth rate", xfmt=lambda q: f"{q:g}", yfmt=lambda q: f"{q:.2f}")
        ins = lambda z: lo <= z[0] <= hi and a < z[1] < b
        for p_, q_ in paths([z for z in v + extra if ins(z)]): svg.line(XX(p_[0]), YY(p_[1]), XX(q_[0]), YY(q_[1]), GY if q_ in extra else col, 1.6)
        for z in v + extra:
            if ins(z): svg.add(f'<circle cx="{XX(z[0]):.1f}" cy="{YY(z[1]):.1f}" r="5" fill="{GY if z in extra else col}"><title>D {z[0]:g}: rate {z[1]:+.4f}</title></circle>')
    t2 += H2 + 84
    h = G.footnote(svg, ["scalar_waves (to 6.15), mode_scalar_grid (5.25 to 52), mode_scalar (55 up); runs of 30 Dec 2026"], None, ["numerical evidence, not yet reviewed; one grid only at 3.4 to 3.475, 4.25 to 6.15 and 28 to 33"], t2 + H2 + 56, "https://github.com/nmoinvaz/choptuik-large-d")
    open(sys.argv[1], "w").write(svg.finish(h))
