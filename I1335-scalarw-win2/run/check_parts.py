"""every part that goes into the tables was made with the state, inner radius and spacing that the current code would take (default_xmin, SETS, refinement by 0.6 and 0.75 at most twice)"""
import csv, glob, os, sys
src = open("D:/choptuik-scalarw/solver/newmath/scalar_waves.py", encoding="utf-8").read()
ns = {}
exec(src[src.index("def default_xmin"):src.index("def regrid")], ns)
exec(src[src.index("SETS = {"):src.index("def bg_path")], ns)
bad = n = 0
for p in sys.argv[1:]:
    s = os.path.basename(p).split("_")[0]
    for r in csv.DictReader(open(p, encoding="utf-8")):
        D, l = float(r["D"]), int(r["l"]); n += 1
        x0 = ns["default_xmin"](l, D); h0 = min(0.02, 0.38 / l)
        if l == 8 and D <= 3.6: h0 = 0.0085 if D == 3.55 else 0.01      # run on finer grids from the start (--refine=0)
        levels = [k for k in range(3) if abs(float(r["xmin"]) - round(x0 * 0.6 ** k, 4)) < 1.01e-4 and abs(float(r["dxi"]) - h0 * 0.75 ** k) < 4e-4]
        why = [w for w, ok in (("state", r["state"] == ns["SETS"][s][D]), ("grid", bool(levels)), ("mutate", not r["mutate"]), ("diss", float(r["diss"]) == 5.0)) if not ok]
        if why and r["rank"] == "1":
            print(os.path.basename(p), why, r["state"], r["xmin"], r["dxi"], "default", x0, h0)
        bad += bool(why)
print(n, "rows,", bad, "off the rules")
sys.exit(int(bad > 0))
