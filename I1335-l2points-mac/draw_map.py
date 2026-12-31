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
        if r["physical"] == "1" and r["converged"] in ("1", "") and float(r["re"]) > -1.2 and float(r["D"]) not in (5.0, 5.5): pts.append((float(r["D"]), float(r["re"]), float(r["im_folded"]) / om(float(r["D"])), "t"))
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
ser = {"A": {}, "B": {}}
for f in ("mode_scalar.csv", "mode_scalar_grid.csv"):
    for r in csv.DictReader(open(R + "solver/inner_conv/data/" + f)):
        if r["l"] != "2" or r.get("solution", "first") != "first" or r.get("method", "series") != "series" or float(r["lambda_re"]) < -0.5 or abs(float(r["lambda_im"])) > 1e-2: continue
        k = "A" if r["class"] == "even" else "B"; D = float(r["D"]); ser[k][D] = max(ser[k].get(D, -9), float(r["lambda_re"]))
u = []
for z in sorted(pts):
    if all(abs(z[0] - q[0]) > 1e-6 or abs(z[1] - q[1]) > 2.5e-3 or abs(z[2] - q[2]) > 4e-3 for q in u): u.append(z)
REF = [(3.4, .237), (3.45, .11), (3.475, .05), (3.5, -.009), (3.6, -.218), (3.7, -.391), (3.8, -.533), (3.9, -.65), (4, -.747), (4.25, -.919), (4.5, -1.02), (4.75, -1.07), (5, -1.085), (5.5, -1.05), (6, -.984), (7, -.866), (8, -.784), (9, -.727), (10, -.686), (11, -.657), (12, -.54), (13, -.434), (14, -.371), (15, -.327), (17, -.273), (19, -.234), (23, -.182), (31, -.127), (55, -.068)]
def ref(D):
    k = max(i for i, q in enumerate(REF[:-1]) if q[0] <= D + 1e-9); (a, x), (b, y) = REF[k], REF[k + 1]; return x + (y - x) * (D - a) / (b - a)
def is_blue(D, re, y): return abs(re - ref(D)) < (0.03 if D < 11.5 else 0.012) and (D < 11.5 or y > 0.98)
blue = [z for z in u if is_blue(*z[:3])]; part = [z for z in u if z[0] > 11.5 and z[2] > 0.98 and not is_blue(*z[:3])]; orange = [z for z in u if z not in blue and z not in part and not (z[0] > 11.5 and z[2] > 0.5) and not (z[0] < 5.2 and z[1] < -0.45)]
if __name__ == "__main__":
    O, BL, PU, GY = G.SERIES[1], G.SERIES[0], G.SERIES[6], G.SERIES[9]
    for n, v in (("orange", orange), ("blue", blue), ("partner", part)): print(n, " ".join(f"{D:g}:{re:+.4f}/{y:.3f}" for D, re, y, s in v))
    svg = G.Svg(860, surface="#ffffff"); lx = lambda d: d - 3
    y = G.caption(svg, 16, 26, "Blue is one line from 3.4 dimensions up; orange is heading for purple", "Top: growth rate times (dimensions - 2). Bottom: what half an echo does to the shape, from same (it comes back) to flipped (it comes back reversed).")
    t0, H = y + 24, 330; X, Y = G.axes(svg, 78, t0, 740, H, (0.36, 14000, "log"), (-15.5, 1.4), "\u200b", "rate x (D - 2)", xfmt=lambda v: "", yfmt=lambda v: f"{v:g}")
    t1, H1 = t0 + H + 34, 200; X1, Y1 = G.axes(svg, 78, t1, 740, H1, (0.36, 14000, "log"), (-0.06, 1.06), "dimensions D (spread out near four)", "after half an echo", xfmt=lambda v: "", yfmt=lambda v: {0.0: "same", 0.5: "between", 1.0: "flipped"}.get(round(v, 2), ""))
    for d, lab in ((3.5, "3.5"), (4, "4"), (5, "5"), (6, "6"), (8, "8"), (12, "12"), (20, "20"), (55, "55"), (200, "200"), (1000, "1,000"), (10000, "10,000")): svg.text(X1(lx(d)), t1 + H1 + 17, lab, size=11, fill=G.INK_SOFT, anchor="middle")
    svg.line(X(0.36), Y(0), X(14000), Y(0), G.INK, 1.6)
    def draw(v, col):
        for a, c in ((0, lambda z: Y(z[1] * (z[0] - 2))), (1, lambda z: Y1(z[2]))):
            q = [(X(lx(z[0])), c(z), z) for z in v if a or z[1] * (z[0] - 2) > -15.5]
            if a == 0: svg.add(f'<polyline fill="none" stroke="{col}" stroke-width="1.6" points="' + " ".join(f"{p:.1f},{r:.1f}" for p, r, z in q) + '"/>')
            for p, r, z in q: svg.add(f'<circle cx="{p:.1f}" cy="{r:.1f}" r="4.4" fill="{col}"><title>D {z[0]:g}: rate {z[1]:+.4f}, turn {z[2]:.3f}</title></circle>')
    draw(part, GY); draw(blue, BL); draw(orange, O); draw([(D, v, 1.0) for D, v in sorted(ser["B"].items())], BL); draw([(D, v, 0.0) for D, v in sorted(ser["A"].items())], PU)
    svg.text(X(1) + 8, Y(0.6), "grows above this line", size=12, fill=G.INK_SOFT)
    svg.text(X(4.6), Y(-1.75), "orange", size=13, fill=O); svg.text(X(110), Y(-2.65), "blue", size=13, fill=BL); svg.text(X(110), Y(-5.9), "purple", size=13, fill=PU); svg.text(X(9.6), Y(-11.5), "blue's partner", size=12, fill=G.INK_SOFT, anchor="end")
    svg.text(X(27), Y(-1.9), "", size=12); svg.text(X1(33), Y1(0.32), "orange to purple:", size=12, fill=G.INK_SOFT, anchor="middle"); svg.text(X1(33), Y1(0.32) + 15, "being solved", size=12, fill=G.INK_SOFT, anchor="middle"); svg.text(X1(11.5), Y1(0.86), "blue locks at 11.7", size=12, fill=BL)
    h = G.footnote(svg, ["scalar_waves (to 5), mode_scalar_grid (5 to 31), mode_scalar (55 up); runs of 30 Dec 2026"], None, ["numerical evidence, not reviewed below 31; one grid only at 3.4, 3.45, 3.475 and 4.25 to 4.75"], t1 + H1 + 56, "https://github.com/nmoinvaz/choptuik-large-d")
    open(sys.argv[1], "w").write(svg.finish(h))
