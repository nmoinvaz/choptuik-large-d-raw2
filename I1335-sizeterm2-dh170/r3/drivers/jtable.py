"""The D = 4 chains by J: c_ell and each piece of it, with the order 2 ratio of the l = 0 (1, 1) row.
    jtable.py FILE.json[:LOG] ...   (each chain JSON, optionally with its log for the ratios)"""
import json, re, sys

rows = []
for arg in sys.argv[1:]:
    f, _, lg = arg.partition(":")
    d = json.load(open(f))
    r = {"J": d["J"], "lam": complex(*d["lam"]) if isinstance(d["lam"], list) else d["lam"], "c": complex(*d["c_ell"]), "pieces": {k: complex(*v["c_ell"]) for k, v in d.get("pieces", {}).items()}}
    r["ratio"] = None
    if lg:
        txt = open(lg, errors="replace").read()
        m = re.findall(r"\(0\.55\d*, \(1, 1\), 0\) residual \S+ source \S+ ratio (\S+)", txt)
        r["ratio"] = float(m[-1]) if m else None
    rows.append(r)
rows.sort(key=lambda r: r["J"])
names = ["cubic", "g11_0", "g11_2", "g11_4", "g20_0", "g20_2", "g20_4"]
print("| J | Re lam | l=0 (1,1) ratio at x 0.55 | Re c | " + " | ".join("Re " + n for n in names) + " |")
print("|---|---|---|---|" + "---|" * len(names))
for r in rows:
    rt = "%.1e" % r["ratio"] if r["ratio"] is not None else "-"
    print("| %d | %.6f | %s | %.3f | " % (r["J"], r["lam"].real, rt, r["c"].real) + " | ".join("%.3f" % r["pieces"].get(n, float("nan")).real for n in names) + " |")
print()
print("| J | Im c | " + " | ".join("Im " + n for n in names) + " |")
print("|---|---|" + "---|" * len(names))
for r in rows:
    print("| %d | %.3f | " % (r["J"], r["c"].imag) + " | ".join("%.3f" % r["pieces"].get(n, float("nan")).imag for n in names) + " |")
