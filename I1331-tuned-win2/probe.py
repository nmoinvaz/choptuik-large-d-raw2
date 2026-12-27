import csv, sys
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt
rows = list(csv.DictReader(open("trial.csv")))
sel = [v for v in rows if v["row"] == "run" and v["sol"] == "1" and v["K"] == "1024" and v["cfl"] == "0.3" and not v["planted"]]
pstar = float([v for v in rows if v["row"] == "bisection" and v["sol"] == "1" and v["K"] == "1024"][0]["p"])
runs = [(float(v["p"]), v["outcome"], float(v["smin_deep"]) if v["smin_deep"] else None) for v in sel]
print(len(runs), len({r[0] for r in runs}), sum(r[2] is None for r in runs), repr(pstar))
print("all changes", [(f"{d:.1e}", f"{p - pstar:.1e}", f"{q - pstar:.1e}") for d, p, q in nt.changes(runs, pstar)])
for p, o, s in sorted(runs, key=lambda r: abs(r[0] - pstar))[:8]:
    print(f"{p - pstar:+.2e} {o} {s}")
for r in (0.0, 1e-13):
    c, f, d, w = nt.verdict(runs, pstar, r)
    print(r, c, f, len(d), len(w))
