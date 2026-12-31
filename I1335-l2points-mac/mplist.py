"""mplist.py [LO]: the 160-bit rows: per state and grid the l = 1 check and every slow l = 2 shape, folded (E, O classes)"""
import csv, glob, os, sys
K = os.path.dirname(os.path.abspath(__file__)); LO = float(sys.argv[1]) if len(sys.argv) > 1 else -1.3
def rows(): return [dict(r, f=os.path.basename(f)) for f in glob.glob(K + "/mp/l*.csv") for r in csv.DictReader(open(f))]
def shapes(rs, tol=3e-3):
    out = []
    for r in rs:
        if float(r["constraint"]) > tol: continue
        w = float(r["omega"]); re, im = float(r["re"]), abs(float(r["im"])); im = min(im, w) if im <= w else 2 * w - im
        if im > w / 2 + 1e-7: im = abs(w - im); c = "O" if r["class"] == "even" else "E"
        else: c = "E" if r["class"] == "even" else "O"
        if all(abs(re - y[0]) + abs(im - y[1]) > 2e-4 or c != y[2] for y in out): out.append((re, im, c))
    return sorted(out, key=lambda z: -z[0])
if __name__ == "__main__":
    R = rows(); keys = sorted({(float(r["D"]), int(r["Nx"]), int(r["M"]), r["beta"]) for r in R})
    for k in keys:
        one = [r for r in R if (float(r["D"]), int(r["Nx"]), int(r["M"]), r["beta"]) == k]; w = float(one[0]["omega"])
        l1 = sorted((abs(float(r["re"]) - 1), float(r["re"]) - 1) for r in one if r["l"] == "1" and abs(float(r["im"])) < 1e-3)
        s = shapes([r for r in one if r["l"] == "2"])
        print(f"{k[0]:8.4f} N{k[1]} M{k[2]} b{k[3]} w/2 {w / 2:.3f} check {l1[0][1] if l1 else float('nan'):+.1e} | " + " | ".join(f"{c} {a:+.5f}" + (f"{b:+.4f}i" if b > 1e-4 else "") for a, b, c in s if a > LO))
