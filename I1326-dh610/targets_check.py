import csv, sys
N = sys.argv[1]; O = sys.argv[2]
new = [r for r in csv.DictReader(open(f"{N}/chain_finite_modes_new.csv")) if r["role"] == "growing"]
dd = list(csv.DictReader(open(f"{O}/mode_finite_dd.csv")))
pairs = list(csv.DictReader(open(f"{N}/chain_finite_pairs.csv")))
for sol, D in (("2", "18.058"), ("3", "24.4812"), ("4", "30.5369")):
    best = min((r for r in pairs if r["solution"] == sol and r["D"] == D), key=lambda r: float(r["known_modes_off_by"]))
    t = float(best["front_Re"])
    for name, rows, col in (("modes_new", new, "rate_re"), ("dd", dd, "Re")):
        c = [r for r in rows if r["solution"] == sol and r["D"] == D and abs(float(r[col]) - t) < 0.05 and abs(float(r.get("rate_im", r.get("Im"))))< 1e-6]
        for r in c: print(f"s{sol} D {D} target block {best['block']} J {best['J']} {t:.9f} {name} J {r['J']} M {r['M']} {float(r[col]):.9f} diff {float(r[col]) - t:+.1e}")
