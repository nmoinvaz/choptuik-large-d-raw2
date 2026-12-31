#!/usr/bin/env python3
"""d6_table.py RES: the table of the solutions of D 6 from the logs in RES (r1, r2, r3), in markdown, for notes/FIFTH_SOLUTION_RT.md section 15."""
import re, sys
R = sys.argv[1]
def deltas(p, stage=None):
    t = open(p).read()
    return [float(x) for x in re.findall(r"^    noise " + (stage or r"1e-\d+") + r":.*? Delta ([0-9.]+) ", t, re.M)]
def last(p, key):
    m = re.findall(key, open(p).read(), re.M)
    return m[-1] if m else "-"
def jac(p): return len(re.findall(r"^  jacobian \d+: \d+ weak", open(p).read(), re.M))
def line(p):
    m = re.search(r"^(SOLVED|NOT SOLVED)(?: \(Delta's error by the rows ([0-9.e+-]+);)?.*? Delta ([0-9.]+)", open(p).read(), re.M)
    return m.groups() if m else (None, None, None)
rows = []
for name, a, b in (("exact, two runs", "r1/6.a.log", "r1/6.log"), ("fast, f64 factors", "r1/6.f.log", None)):
    s, err, d = line(f"{R}/{b or a}")
    t = open(f"{R}/{a}").read()
    rows.append((name, re.search(r"start Delta ([0-9.]+)", t)[1], s, d, err or "-", jac(f"{R}/{a}") + (jac(f"{R}/{b}") if b else 0)))
print("| run | start Δ | end | Δ | error by the rows | Jacobians |\n|---|---|---|---|---|---|")
for r in rows: print("| " + " | ".join(str(x) for x in r) + " |")
for name, p in (("second start, stopped", "r2/6.f.log"), ("stored state, continued to 1e-26, stopped", "r3/stored.rts.log"), ("first end state, continued to 1e-26, stopped", "r3/mine.rts.log")):
    t = open(f"{R}/{p}").read()
    d = [float(x) for x in re.findall(r"^    noise \S+:.*? Delta ([0-9.]+) ", t, re.M)]
    print(f"| {name} | {re.search(r'start Delta ([0-9.]+)', t)[1]} | not ended | {d[-1]:.10f} (range {min(d[-30:]):.10f} to {max(d[-30:]):.10f} over the last 30 steps) | {last(f'{R}/{p}', r'Delta [0-9.]+ [+-][0-9.e+-]+ \+- ([0-9.e+-]+)')} | {jac(f'{R}/{p}')} |")
