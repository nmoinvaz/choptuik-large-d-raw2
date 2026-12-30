"""the note's two tables from scalar_waves_rates.csv and scalar_waves_cross.csv, written over RATETABLE and CROSSTABLE (or over the tables written before)"""
import csv, re
R = "D:/choptuik-scalarw/solver/newmath/"
rows = list(csv.DictReader(open(R + "scalar_waves_rates.csv", encoding="utf-8")))
Ds = [3.4, 3.5, 3.55, 3.6, 3.65, 3.7, 3.8, 3.85, 3.9, 3.95, 4.0, 5.0]; LS = [2, 3, 4, 6, 8]


def cell(D, l):
    here = [r for r in rows if float(r["D"]) == D and int(r["l"]) == l]
    if not here:
        return "not run"
    good = [r for r in here if r["physical"] == "1" and float(r["residual"]) < 1e-4]
    if not good:
        return "none kept"
    v = max(float(r["re"]) for r in good)
    return f"{v:+.4f}".replace("-", "−")


t = "| D | " + " | ".join(f"l = {l}" for l in LS) + " |\n|" + "---|" * 6 + "\n"
t += "\n".join(f"| {D:g} | " + " | ".join(cell(D, l) for l in LS) + " |" for D in Ds)
cr = list(csv.DictReader(open(R + "scalar_waves_cross.csv", encoding="utf-8")))
c = "| l | between D | crossing, linear | crossing, parabola |\n|---|---|---|---|\n"
lines = []
for l in LS:
    z = [r for r in cr if int(r["l"]) == l and r["zero_between"]]
    if not z:
        continue
    lin = sorted({f"{float(r['D_zero_linear']):.3f}" for r in z}); par = sorted({f"{float(r['D_zero_quadratic']):.3f}" for r in z if r["D_zero_quadratic"]})
    lines.append(f"| {l} | {z[0]['zero_between'].replace('..', ' and ')} | {', '.join(lin)} | {', '.join(par) or '—'} |")
print(t); print(c + "\n".join(lines))
p = "D:/choptuik-scalarw/notes/SCALAR_WAVES.md"
s = open(p, encoding="utf-8").read()
s = s.replace("RATETABLE", t) if "RATETABLE" in s else re.sub(r"\| D \| l = 2 .*?(?=\n\n)", lambda m: t, s, flags=re.S)
s = s.replace("CROSSTABLE", c + "\n".join(lines)) if "CROSSTABLE" in s else re.sub(r"\| l \| between D .*?(?=\n\n)", lambda m: c + "\n".join(lines), s, flags=re.S)
open(p, "w", encoding="utf-8", newline="\n").write(s)
