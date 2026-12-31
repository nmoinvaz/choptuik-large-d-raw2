import csv, glob, os, sys
K = os.path.dirname(os.path.abspath(__file__)); rows = [r for f in glob.glob(K + "/fol/l2_*.csv") for r in csv.DictReader(open(f))]
lo = float(sys.argv[1]) if len(sys.argv) > 1 else -1.0
for D in sorted({float(r["D"]) for r in rows}):
    for par in ("even", "odd"):
        for Nx in sorted({int(r["Nx"]) for r in rows if float(r["D"]) == D}):
            s = {}
            for r in rows:
                if float(r["D"]) == D and r["class"] == par and int(r["Nx"]) == Nx and r["physical"] == "1" and float(r["re"]) > lo: s[round(float(r["re"]), 3), round(float(r["im"]), 3)] = float(r["im"]) / float(r["omega"])
            print(f"{D:7.3f} {par:4} Nx {Nx} | " + "  ".join(f"{a:+.3f} {b:+.3f}i ({v:.3f}w) [{a * (D - 2):+.2f}]" for (a, b), v in sorted(s.items(), reverse=True)[:5]))
