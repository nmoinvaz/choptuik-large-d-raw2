import csv, glob, re, sys
R = "/home/nathan/Worktrees/choptuik-large-d/midcount/hp/data/solutions_all_D.csv"
rows = list(csv.DictReader(open(R)))
out = []
for p in sorted(glob.glob("/home/nathan/Source/out-midcount/rates/all/s*_*_G*.solve")):
    m = re.search(r"s(\d+)_([0-9.]+)_(G\d+)\.solve$", p)
    k, D, g = int(m[1]), float(m[2]), m[3]
    per = None
    for l in open(p):
        if l.startswith(("SOLVED", "NOT SOLVED")):
            per = l.split()[l.split().index("period") + 1]
    if per is None: continue
    cand = [r for r in rows if int(r["solution"]) == k and abs(float(r["D"]) - D) < 1e-6]
    best = min(cand, key=lambda r: float(r["error"] or 1)) if cand else None
    out.append((k, D, g, per, best))
for k, D, g, per, b in out:
    if b is None: print(f"s{k} D {D:g} {g}: period {float(per):.15f} no stored row"); continue
    d = float(per) - float(b["Delta"])
    print(f"s{k} D {D:g} {g}: period {float(per):.15f} stored {float(b['Delta']):.15f} diff {d:+.2e} err {b['error']} ({b['method']})")
