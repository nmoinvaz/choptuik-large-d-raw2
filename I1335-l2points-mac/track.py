"""track.py: the three slow shapes by dimension and grid: B (odd class, real, then a pair), its partner, and S (the swinging pair, even class), plus the l = 1 check"""
import csv, glob, os
K = os.path.dirname(os.path.abspath(__file__))
def load(l): return [{k: (float(v) if k not in ("class",) else v) for k, v in r.items()} for f in glob.glob(K + f"/fol/l{l}_*.csv") for r in csv.DictReader(open(f))]
R = load(2)
def pick(D, Nx, par): return [r for r in R if r["D"] == D and r["Nx"] == Nx and r["class"] == par and r["physical"] == 1]
def uniq(v):
    o = []
    for z in sorted(v, key=lambda z: -z[0]):
        if all(abs(z[0] - y[0]) + abs(z[1] - y[1]) > 2e-3 for y in o): o.append(z)
    return o
if __name__ == "__main__":
    for D in sorted({r["D"] for r in R}):
        for Nx in sorted({r["Nx"] for r in R if r["D"] == D}):
            e, o = pick(D, Nx, "even"), pick(D, Nx, "odd"); w = (e + o)[0]["omega"]
            real = uniq([(r["re"], r["im"]) for r in o if r["im"] < 0.02 * w]); sw = uniq([(r["re"], r["im"]) for r in e if r["im"] < 0.6 * w and r["im"] > 0.02 * w]); er = uniq([(r["re"], r["im"]) for r in e if r["im"] <= 0.02 * w]); op = uniq([(r["re"], r["im"]) for r in o if 0.02 * w <= r["im"] < 0.3 * w])
            f = lambda v, n=3: " ".join(f"{a:+.4f}{b:+.3f}i" if abs(b) > 1e-3 else f"{a:+.4f}" for a, b in v[:n])
            print(f"{D:7.3f} Nx {Nx:.0f} | odd real: {f(real)} | odd pair: {f(op, 1)} | even swinging: {f(sw, 2)} | even real: {f(er, 2)}")
    for r in sorted(load(1), key=lambda r: (r["D"], r["Nx"], r["class"])):
        if abs(r["re"] - 1) < 0.1 and r["im"] < 0.05: print(f"l=1 D {r['D']:.3f} Nx {r['Nx']:.0f} {r['class']} rate-1 {r['re'] - 1:+.2e} constraint {r['constraint']:.0e}")
