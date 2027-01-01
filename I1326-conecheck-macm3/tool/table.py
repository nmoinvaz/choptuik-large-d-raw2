"""table.py CODE RUNS OUT [--write] [--mutate=shift]

CODE is the code repository (the stored rows are read from its HEAD, so a second run compares with the same rows), RUNS
the folder of sched.py's records, OUT a folder for this script's files.  Makes OUT/table.md and OUT/table.csv: each row's
cone points (its N less the other pieces'), stored period and error, the new period at the stored M, their difference, the
step in M + 8 and in 10 % more points (each the new period minus that one, the sign of the stored tables), and the tail
ratio before and after.  A row has moved when the difference is above 1e-8 or
above the stored error.  --write puts the moved rows that have both steps into hp/data/points_log_s4.csv and
points_log_s6_s11.csv, made by log_colloc.py's `steps` and `rows`.  Exit 1 when a row's tail ratio is 1 or more or a moved
row lacks a step.  --mutate=shift adds 1e-6 to every new period before the comparison: every row must then count as moved,
so every row without a step in M fails."""
import csv
import glob
import io
import json
import os
import subprocess
import sys

a = [v for v in sys.argv[1:] if not v.startswith("--")]
code, runs, out = a
write, shift = "--write" in sys.argv, 1e-6 if "--mutate=shift" in sys.argv else 0.0
os.makedirs(out, exist_ok=True)
tool = f"{code}/solver/inner_conv/log_colloc.py"
FILES = {4: "hp/data/points_log_s4.csv", 6: "hp/data/points_log_s6_s11.csv", 8: "hp/data/points_log_s6_s11.csv"}


def head(path):
    return subprocess.run(["git", "-C", code, "show", f"HEAD:{path}"], check=True, capture_output=True, text=True).stdout


def last(tag):
    """the solved record of the job TAG, or of its rerun from its own state"""
    for t in (tag + "again", tag):
        path = f"{runs}/{t}.jsonl"
        if os.path.exists(path):
            r = [v for v in map(json.loads, open(path)) if v["ok"]]
            if r:
                return r[-1]


stored = {(int(r["solution"]), float(r["D"])): r for p in set(FILES.values()) for r in csv.DictReader(io.StringIO(head(p)))}
back = [json.loads(v) for v in open(f"{runs}/back_points.jsonl")] if os.path.exists(f"{runs}/back_points.jsonl") else []
new, table, bad = {}, [], []
for note in sorted(glob.glob(f"{runs}/base/*")):
    k, D, M, inner, cone, ue, u0, cut, old, state, tag = open(note).read().split()
    k, M = int(k), int(M)
    base = last(tag.removesuffix("again"))
    mstep, nstep = last(f"s{k}_D{D}_mstep"), last(f"s{k}_D{D}_nstep")
    s = stored[k, float(D)]
    d = float(base["Delta"]) + shift - float(s["Delta"])
    err = float(s["error"]) if s["error"] else None
    moved = abs(d) > min(1e-8, err or 1)
    sm, sn = (None if r is None else float(base["Delta"]) - float(r["Delta"]) for r in (mstep, nstep))
    error = ""
    if mstep and nstep:
        with open(f"{out}/ordered_{k}_{D}.jsonl", "w") as h:
            h.writelines(json.dumps(r) + "\n" for r in (mstep, nstep, base))
        point = f"{out}/points_{k}_{D}.jsonl"
        subprocess.run([sys.executable, tool, "steps", point, f"{out}/ordered_{k}_{D}.jsonl"], check=True, capture_output=True)
        p = json.loads(open(point).read())
        for b in back:
            if (float(b["D"]), b["M"], b["degrees"]) == (float(D), M, base["degrees"]):
                p.update({v: b[v] for v in ("returns", "back_off", "back_error")})
        with open(point, "w") as h:
            h.write(json.dumps(p) + "\n")
        subprocess.run([sys.executable, tool, "rows", f"{out}/row_{k}_{D}.csv", f"{k}:macbook-air-m3:{point}"], check=True, capture_output=True)
        line = open(f"{out}/row_{k}_{D}.csv").read().split("\n")[1]
        error = next(csv.DictReader(open(f"{out}/row_{k}_{D}.csv")))["error"]
        if moved:
            new[k, float(D)] = line
    elif moved:
        bad.append(f"{k} D {D}: moved by {d:+.1e}, " + " and ".join(n for n, r in (("step in M", mstep), ("step in points", nstep)) if r is None) + " missing")
    ratio = base["tail_ratio"]
    if ratio is None or not ratio < 1:
        bad.append(f"{k} D {D}: tail ratio {ratio}")
    before = int(s["N"]) - sum(map(int, inner.split("+")))
    table.append(dict(solution=k, D=D, M=M, cone_before=before, cone=cone, stored=s["Delta"], stored_error=s["error"], new=base["Delta"][:14],
                      difference=f"{d:+.1e}", M_step="" if sm is None else f"{sm:+.1e}", N_step="" if sn is None else f"{sn:+.1e}",
                      new_error=error, ratio_before=s["tail_ratio"], ratio_after="" if ratio is None else f"{ratio:.0e}",
                      too_small="no error stored" if err is None else (f"{abs(d) / err:.1f} times" if abs(d) > err else "no"),
                      seconds=f"{sum(r['seconds'] for r in (base, mstep, nstep) if r):.0f}",
                      GB=f"{max(r['GB'] for r in (base, mstep, nstep) if r):.1f}"))
table.sort(key=lambda r: (r["solution"], float(r["D"])))
if not table:
    sys.exit("no rows")
with open(f"{out}/table.csv", "w", newline="") as h:
    w = csv.DictWriter(h, list(table[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(table)
names = ["solution", "D", "M", "cone before", "cone", "stored period", "stored error", "new period", "new minus stored", "step in M",
         "step in points", "new error", "tail ratio before", "after", "stored error too small", "s", "GB"]
with open(f"{out}/table.md", "w") as h:
    h.write("| " + " | ".join(names) + " |\n|" + "---|" * len(names) + "\n")
    h.writelines("| " + " | ".join(str(v) or "none" for v in r.values()) + " |\n" for r in table)
print(open(f"{out}/table.md").read())
counts = {t: sum(abs(float(r["new"]) - float(r["stored"]) + shift) > t for r in table) for t in (1e-8, 1e-7, 1e-6)}
print(f"{len(table)} rows; moved by more than 1e-8: {counts[1e-8]}, 1e-7: {counts[1e-7]}, 1e-6: {counts[1e-6]}; stored error too small: "
      f"{sum(r['too_small'] not in ('no', 'no error stored') for r in table)} of {sum(bool(r['stored_error']) for r in table)}")
if write and not shift:
    for path in sorted(set(FILES.values())):
        lines = open(f"{code}/{path}").read().split("\n")
        for i, v in enumerate(lines[1:], 1):
            if v:
                k, D = v.split(",")[:2]
                lines[i] = new.get((int(k), float(D)), v)
        with open(f"{code}/{path}", "w") as h:
            h.write("\n".join(lines))
        print("wrote", path)
for b in bad:
    print("FAIL", b)
sys.exit(bool(bad))
