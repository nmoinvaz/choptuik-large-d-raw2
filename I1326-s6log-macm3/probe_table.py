#!/usr/bin/env python3
"""Tables from probe.jsonl.

usage: probe_table.py > probe_table.md
"""
import json

records = [json.loads(line) for line in open("probe.jsonl")]
runs = [r for r in records if not r["name"].endswith("_svd")]
svds = [r for r in records if r["name"].endswith("_svd")]

print("First Newton step from the series seed (uend 1.3, M 41).\n")
print("| case | residual Y | residual Z | residual cone | step max | step norm | full Newton |")
print("|---|---|---|---|---|---|---|")
for r in runs:
    if "newton" in r:
        last = r["newton"][-1]
        off = last["period"] / r["table"] - 1
        end = f"period {last['period']:.10f}, {off:+.1e} off" if last["step"] < 1e-6 else (
            f"fails: step {last['step']:.1f} after {len(r['newton'])}, {off:+.0%} off")
    else:
        end = "not run"
    y, z, c = r["start_residual"]
    print(f"| {r['name']} | {y:.1e} | {z:.1e} | {c:.1e} | {r['first_step']:.2e} | {r['first_step_norm']:.2e} | {end} |")

print("\nWhere the first step sits: share of its squared norm.\n")
keys = ["U<=0.5", "0.5<U<0.95", "|U-1|<=0.05", "U>1.05"]
bands = ["m=1", "m=3..9", "m=11..21", "m>=23"]
print("| case | " + " | ".join(keys + bands) + " |")
print("|---" * 9 + "|")
for r in runs:
    f = r["first"]
    print(f"| {r['name']} | " + " | ".join(f"{f['radius'][k]:.4f}" for k in keys) + " | "
          + " | ".join(f"{f['harmonic'][k]:.4f}" for k in bands) + " |")

print("\nStep norm over state norm, by region.\n")
print("| case | " + " | ".join(keys) + " |")
print("|---" * 5 + "|")
for r in svds:
    print(f"| {r['name']} | " + " | ".join(f"{r['first']['relative'][k]:.1e}" for k in keys) + " |")

print("\nSmallest singular values of R J at the start (R the row scaling of the solver's factors).\n")
print("| case | largest | s1 | s2 | s3 | s4 | s5 | check miss |")
print("|---" * 8 + "|")
for r in svds:
    v = r["svd"]
    print(f"| {r['name']} | {v['largest']:.2f} | " + " | ".join(f"{q:.1e}" for q in v["smallest"]) + f" | {v['check_miss']:.0e} |")

print("\nThe scaled residual along the smallest left vector, and what it makes of the step.\n")
print("| case | scaled residual norm | component along u1 | component / s1 | step along v1 | step norm | share of step in five smallest |")
print("|---" * 7 + "|")
for r in svds:
    v = r["svd"]
    along = v["residual_along"][0] * v["residual_norm"]
    print(f"| {r['name']} | {v['residual_norm']:.1e} | {along:.1e} | {along / v['smallest'][0]:.2e} | "
          f"{abs(v['step_along'][0]):.2e} | {r['first_step_norm']:.2e} | {v['share_of_five']:.3f} |")

print("\nFive damped steps of 0.1.\n")
print("| case | start period | 1 | 2 | 3 | 4 | 5 |")
print("|---" * 7 + "|")
for r in runs:
    if "damped" in r:
        for key, form in (("period", ".4f"), ("step", ".2f"), ("residual", ".1e")):
            label = {"period": "period", "step": "step max", "residual": "residual before the step"}[key]
            first = f"{r['start_period']:.4f}" if key == "period" else ""
            print(f"| {r['name']} {label} | {first} | " + " | ".join(format(d[key], form) for d in r["damped"]) + " |")

by = {r["name"]: r["svd"]["smallest"] for r in svds}
a, b = by["s4_D12_N64_svd"], by["s6_D12_N64_svd"]
print("\nRatios of the singular values.\n")
print("| ratio | 1 | 2 | 3 | 4 | 5 |")
print("|---" * 6 + "|")
print("| solution 4 / solution 6 | " + " | ".join(f"{p / q:.1e}" for p, q in zip(a, b)) + " |")
print(f"| s2 / s1, solution 4 and solution 6 | {a[1] / a[0]:.1e} | {b[1] / b[0]:.1e} | | | |")
