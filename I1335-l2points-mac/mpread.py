import csv, glob, os, sys
K = os.path.dirname(os.path.abspath(__file__)); R = {}
for f in glob.glob(K + "/mpg/*.csv"):
    for r in csv.DictReader(open(f)):
        if float(r["constraint"]) < 1e-3: R.setdefault((float(r["D"]), int(r["l"]), int(r["Nx"])), []).append((float(r["re"]), abs(float(r["im"])), float(r["omega"])))
if __name__ == "__main__":
    for k in sorted(R):
        if k[1] == 1: print(f"D {k[0]:.3f} N {k[2]}: known rate 1 ->", min((round(z[0], 5) for z in R[k] if z[1] < 0.02), key=lambda v: abs(v - 1)))
    for k in sorted(R):
        if k[1] == 2: print(f"D {k[0]:.3f} N {k[2]}:", "  ".join(sorted({f"{a:+.5f} {b / w:.4f}" for a, b, w in R[k] if a > -1.0}, reverse=True)[:9]))
