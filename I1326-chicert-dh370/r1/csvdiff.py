"""Windows of the defect tables of this run against data/exist2_defect.csv (the staged orbit files)."""
import csv, sys
old = {r["window"]: r for r in csv.DictReader(open(sys.argv[1]))}
new = {}
for f in sys.argv[2:]:
    for r in csv.DictReader(open(f)):
        new[r["window"]] = r
cols = [c for c in next(iter(old.values())) if c != "window"]
print(len(old), len(new), "windows")
for c in cols:
    q = [float(new[w][c]) / float(old[w][c]) for w in old]
    print(f"{c}: new over old from {min(q):.4f} to {max(q):.4f}")
print("largest residual q, W of this run:", max(float(r["residual_q"]) for r in new.values()), max(float(r["residual_W"]) for r in new.values()))
