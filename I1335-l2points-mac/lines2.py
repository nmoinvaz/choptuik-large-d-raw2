"""every slow shape per D on the finer of two agreeing grids: Re, |Im| folded to [0, omega / 2] with its class (E, O); class pairs (even im, odd omega - im) are the same shape"""
import track as T, sys
for D in sorted({r["D"] for r in T.R}):
    Ns = sorted({r["Nx"] for r in T.R if r["D"] == D}); N0, N1 = Ns[0], Ns[min(1, len(Ns) - 1)]
    def lst(N):
        out = []
        for c in ("even", "odd"):
            for r in T.pick(D, N, c):
                w = r["omega"]; im = min(r["im"], abs(w - r["im"])); flip = r["im"] > w / 2 + 1e-6
                out.append((r["re"], im, ("E" if (c == "even") != flip else "O"), w))
        o = []
        for z in sorted(out, key=lambda z: -z[0]):
            if all(abs(z[0] - y[0]) + abs(z[1] - y[1]) > 1.5e-3 * (1 + (z[0] < -1)) or z[2] != y[2] for y in o): o.append(z)
        return o
    a, b = lst(N0), lst(N1); s = []
    for z in b:
        if z[0] < float(sys.argv[1] if len(sys.argv) > 1 else -1.3): continue
        d = min((abs(z[0] - y[0]) + abs(z[1] - y[1]) for y in a if y[2] == z[2]), default=9)
        s.append(f"{z[2]} {z[0]:+.4f}" + (f"{z[1]:+.4f}i" if z[1] > 2e-3 else "        ") + ("" if d < 5e-3 else f"(?{d:.0e})"))
    print(f"{D:7.4f} w {b[0][3]:.4f} Nx {N0:.0f},{N1:.0f} | " + " | ".join(s))
