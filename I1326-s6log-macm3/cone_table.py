"""The one table: two measures of the cone's |U - 1|^p beside works or fails, from cone.jsonl and the diag4 and sweep logs.

E_N as in cone_exponent.py (lowest harmonic), N^p the solver author's measure.  A measure separates when every working
case lies on one side of every failing one.  Exit 0 if N^p separates, 1 if not.  It exits 1 with all rows;
--mutate=nosweep leaves out the D 12 and 11 sweep and must exit 0.

usage: cone_table.py [--mutate=nosweep]
"""
import json
import math
import re
import sys

TABLE_D20 = 3.08239958287757

with open("cone.jsonl") as f:
    cases = [json.loads(line) for line in f]
rows = []
for c in cases:
    if c["solution"] == 3 or c["result"] == "not run":
        continue
    rows.append((c["solution"], c["D"], c["M"], c["N"], c["p"], c["E_1"], c["E_M"], c["result"]))
d20 = next(c for c in cases if c["solution"] == 6 and c["D"] == "20")
for n in (36, 40, 44):
    with open(f"logs/diag4_m29n{n}.log") as f:
        period = float(re.findall(r"Delta after ([0-9.]+)", f.read())[-1])
    rows.append((6, "20", 29, n, d20["p"], d20["E_1_at"][str(n)], None,
                 f"fails: converged to {period:.3f}, table {TABLE_D20:.3f}"))
for D in () if "--mutate=nosweep" in sys.argv else ("12", "11"):
    c = next(c for c in cases if c["solution"] == 6 and c["D"] == D)
    for n in (48, 56, 64, 88):
        with open(f"logs/sweep_D{D}_M41_N{n}_u1.3.log") as f:
            last = re.findall(r"eq Y (\S+) eq Z (\S+) cone (\S+); step (\S+) damping \S+ Delta after (\S+)", f.read())[-1]
        done = float(last[3]) < 1e-10 and max(map(float, last[:3])) < 1e-20
        result = f"fails: converged to {float(last[4]):.3f}, table {c['period_from_state']:.3f}" if done else "fails: not converged"
        rows.append((6, D, 41, n, c["p"], c["E_1_at"][str(n)], None, result))

print("| solution | D | M | N | Re p | E_N, harmonic 1 | E_N, top harmonic | log10 N^p | result |")
print("|---|---|---|---|---|---|---|---|---|")
for s, D, M, N, p, e1, eM, result in rows:
    print(f"| {s} | {D} | {M} | {N} | {p:.2f} | {e1:.0e} | {'-' if eM is None else f'{eM:.0e}'} | {p * math.log10(N):.1f} | {result} |")

works = [r for r in rows if r[7] == "works"]
fails = [r for r in rows if r[7] != "works"]
for name, value in (("E_N below a threshold fails", lambda r: -math.log10(r[5])),
                    ("N^p above a threshold fails", lambda r: r[4] * math.log10(r[3]))):
    hi, lo = max(map(value, works)), min(map(value, fails))
    print(f"\n{name}: largest working {hi:.1f}, smallest failing {lo:.1f} in log10: {'separates' if hi < lo else 'does NOT separate'}")
sys.exit(0 if hi < lo else 1)
