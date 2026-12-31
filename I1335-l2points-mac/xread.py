import csv, glob, os
K = os.path.dirname(os.path.abspath(__file__)); T = {}
for f in sorted(glob.glob(K + "/mpx/l*_x1.[34]_*.csv")):
    rows = sorted({(round(float(r["re"]), 5), round(abs(float(r["im"])), 5), float(r["omega"])) for r in csv.DictReader(open(f)) if float(r["constraint"]) < 1e-3}, reverse=True)
    b = os.path.basename(f); T[(float(b.split("_D")[1].split("_")[0]), b[1], b.split("_x")[1][:3])] = rows
for k, rows in sorted(T.items()):
    if rows: print(k[0], "l", k[1], "x", k[2], " ".join(f"{a:+.5f}/{b / w:.4f}" for a, b, w in rows if a < 1.01)[:170])
