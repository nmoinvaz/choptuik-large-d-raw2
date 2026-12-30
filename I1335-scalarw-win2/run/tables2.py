"""the note's two tables, from scalar_waves_rates.csv and scalar_waves_cross.csv, written over the tables under the same headings in notes/SCALAR_WAVES.md (--print: only shown)"""
import csv
import re
import sys

R = "D:/choptuik-scalarw/solver/newmath/"
NOTE = "D:/choptuik-scalarw/notes/SCALAR_WAVES.md"
rows = list(csv.DictReader(open(R + "scalar_waves_rates.csv", encoding="utf-8")))
cr = list(csv.DictReader(open(R + "scalar_waves_cross.csv", encoding="utf-8")))
DS = [3.4, 3.5, 3.55, 3.6, 3.65, 3.7, 3.8, 3.85, 3.9, 3.95, 4.0, 5.0]
LS = [2, 3, 4, 6, 8]


def minus(s):
    return s.replace("-", "−")


def cell(D, l):
    here = [r for r in rows if float(r["D"]) == D and int(r["l"]) == l]
    if not here:
        return "not run"
    good = [r for r in here if r["physical"] == "1" and float(r["residual"]) < 1e-4]
    if not good:
        return "none kept"
    return minus(f"{max(float(r['re']) for r in good):+.4f}")


rates = "| D | " + " | ".join(f"l = {l}" for l in LS) + " |\n|" + "---|" * 6 + "\n"
rates += "\n".join(f"| {D:g} | " + " | ".join(cell(D, l) for l in LS) + " |" for D in DS)

lines = []
for l in LS:
    for label, sets, grids in ((f"{l}", ("m1", "m2"), ("base", "fine")), (f"{l}, published rate at D = 4", ("m1", "m2"), ("published4",))):
        z = [r for r in cr if int(r["l"]) == l and r["zero_between"] and r["set"] in sets and r["grid"] in grids]
        if not z or (grids == ("published4",) and not any(r["zero_between"].endswith("..4") for r in z)):
            continue
        span = " or ".join(sorted({r["zero_between"].replace("..", " and ") for r in z}))
        cells = []
        for key in ("D_zero_linear", "D_zero_quadratic", "D_zero_cubic"):
            v = sorted({f"{float(r[key]):.3f}" for r in z if r[key]})
            cells.append(", ".join(v) or "—")
        lines.append(f"| {label} | {span} | " + " | ".join(cells) + " |")
cross = "| l | between D | crossing, linear | crossing, parabola | crossing, cubic |\n|---|---|---|---|---|\n" + "\n".join(lines)

print(rates)
print()
print(cross)
if "--print" not in sys.argv:
    s = open(NOTE, encoding="utf-8").read()
    s, a = re.subn(r"\| D \| l = 2 .*?(?=\n\n)", lambda m: rates, s, flags=re.S)
    s, b = re.subn(r"\| l \| between D .*?(?=\n\n)", lambda m: cross, s, flags=re.S)
    assert a == 1 and b == 1, (a, b)
    open(NOTE, "w", encoding="utf-8", newline="\n").write(s)
    print("wrote", NOTE)
