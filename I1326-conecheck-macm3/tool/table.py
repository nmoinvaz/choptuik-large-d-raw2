"""table.py CODE RUNS OUT [--write] [--mutate=shift]

CODE is the code repository (the stored rows are read from its HEAD, so a second run compares with the same rows), RUNS
the folder of run.sh's records, OUT a folder for this script's files.  Makes OUT/table.md and OUT/table.csv: each row's
stored period and error, the new period, their difference, the step in M and in points, and the tail ratio before and
after.  --write puts the new rows into hp/data/points_log_s4.csv and points_log_s6_s11.csv, made by log_colloc.py's
`steps` and `rows`.  Exit 1 when a row is missing, has no error or has a tail ratio of 1 or more.  --mutate=shift adds
1e-6 to every new period before the comparison: every row with a stored error must then count as outside it."""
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


stored = {(int(r["solution"]), float(r["D"])): r for p in set(FILES.values()) for r in csv.DictReader(io.StringIO(head(p)))}
back = [json.loads(v) for v in open(f"{runs}/back_points.jsonl")] if os.path.exists(f"{runs}/back_points.jsonl") else []
new, table, bad = {}, [], []
for note in sorted(glob.glob(f"{runs}/base/*")):
    k, D, M, inner, cone, ue, u0, cut, old, state, tag = open(note).read().split()
    k, M = int(k), int(M)
    recs = [r for r in map(json.loads, open(f"{runs}/s{k}.jsonl")) if r["D"] == D and r["ok"]]
    base = [r for r in recs if r["state"] == os.path.basename(state)]
    deg = base[-1]["degrees"] if base else None
    mstep = [r for r in recs if r["M"] == M + 8 and r["degrees"] == deg]
    nstep = [r for r in recs if r["M"] == M and r["degrees"] != deg and r["degrees"].endswith("+" + cone)]
    if not (base and mstep and nstep):
        bad.append(f"{k} D {D}: base {len(base)}, M step {len(mstep)}, point step {len(nstep)}")
        continue
    with open(f"{out}/ordered_{k}_{D}.jsonl", "w") as h:
        h.writelines(json.dumps(r) + "\n" for r in (mstep[-1], nstep[-1], base[-1]))
    point = f"{out}/points_{k}_{D}.jsonl"
    subprocess.run([sys.executable, tool, "steps", point, f"{out}/ordered_{k}_{D}.jsonl"], check=True, capture_output=True)
    p = json.loads(open(point).read())
    for b in back:
        if (float(b["D"]), b["M"], b["degrees"]) == (float(D), M, deg):
            p.update({v: b[v] for v in ("returns", "back_off", "back_error")})
    with open(point, "w") as h:
        h.write(json.dumps(p) + "\n")
    subprocess.run([sys.executable, tool, "rows", f"{out}/row_{k}_{D}.csv", f"{k}:macbook-air-m3:{point}"], check=True, capture_output=True)
    row = next(csv.DictReader(open(f"{out}/row_{k}_{D}.csv")))
    s = stored[k, float(D)]
    d = float(row["Delta"]) + shift - float(s["Delta"])
    err = float(s["error"]) if s["error"] else None
    new[k, float(D)] = open(f"{out}/row_{k}_{D}.csv").read().split("\n")[1]
    if not row["error"]:
        bad.append(f"{k} D {D}: no error, missing {row['missing']}")
    if not base[-1]["tail_ratio"] < 1:
        bad.append(f"{k} D {D}: tail ratio {base[-1]['tail_ratio']:.1e}")
    table.append(dict(solution=k, D=D, M=M, cone=cone, stored=s["Delta"], stored_error=s["error"], new=row["Delta"],
                      difference=f"{d:+.1e}", new_error=row["error"], M_step=row["M_step"], N_step=row["N_step"],
                      ratio_before=s["tail_ratio"], ratio_after=f"{base[-1]['tail_ratio']:.0e}",
                      outside="no error stored" if err is None else (f"{abs(d) / err:.1f} times" if abs(d) > err else "no"),
                      seconds=f"{p['seconds_all']:.0f}", GB=f"{max(base[-1]['GB'], mstep[-1]['GB'], nstep[-1]['GB']):.1f}"))
table.sort(key=lambda r: (r["solution"], float(r["D"])))
if not table:
    sys.exit("no rows:\n" + "\n".join(bad))
with open(f"{out}/table.csv", "w", newline="") as h:
    w = csv.DictWriter(h, list(table[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(table)
names = ["solution", "D", "M", "cone", "stored period", "stored error", "new period", "new minus stored", "new error",
         "step in M", "step in points", "tail ratio before", "after", "outside the stored error", "s, three solves", "GB"]
with open(f"{out}/table.md", "w") as h:
    h.write("| " + " | ".join(names) + " |\n|" + "---|" * len(names) + "\n")
    h.writelines("| " + " | ".join(str(v) or "none" for v in r.values()) + " |\n" for r in table)
print(open(f"{out}/table.md").read())
moved = {t: sum(abs(float(r["difference"])) > t for r in table) for t in (1e-8, 1e-7, 1e-6)}
print(f"{len(table)} rows; moved by more than 1e-8: {moved[1e-8]}, 1e-7: {moved[1e-7]}, 1e-6: {moved[1e-6]}; "
      f"outside the stored error: {sum(r['outside'] not in ('no', 'no error stored') for r in table)} of {sum(bool(r['stored_error']) for r in table)}")
if write and not bad and not shift:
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
