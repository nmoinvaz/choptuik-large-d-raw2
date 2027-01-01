"""How many points the light cone's piece needs, from every stored record that has a cone_tail.

rule.py CODE RAWCLONE SCRATCH OUT.csv [--mutate=half]

CODE is a checkout of choptuik-large-d, RAWCLONE a clone of choptuik-large-d-raw2 (its origin/main is read).  States are
copied to SCRATCH, where the exponents p are cached in p.json.  One line per point and M: p, the cone points of the
records, the tail ratios, and the fitted number of cone points at which the last coefficient equals the smallest
singular value (need).  The check is that every record with at least M cone points has a tail ratio below 1;
--mutate=half asks the same from M/2 points and must fail.  Exit 1 if the check fails."""

import collections
import csv
import json
import math
import os
import subprocess
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
CODE, RAW, SCRATCH, OUT = args
half = "--mutate=half" in sys.argv


def git(*a):
    return subprocess.run(["git", "-C", RAW, *a], capture_output=True, check=True).stdout


tree = git("ls-tree", "-r", "--name-only", "origin/main").decode().split("\n")
where = collections.defaultdict(list)
for path in tree:
    where[os.path.basename(path)].append(path)

recs, states = [], {}
for line in git("grep", '"cone_tail"', "origin/main", "--", "*.jsonl").decode().split("\n"):
    if not line:
        continue
    f = line.split(":", 2)[1]
    r = json.loads(line[line.index("{"):])
    if not (r.get("ok") and r.get("fine") and r.get("tail_ratio") is not None and r.get("cone_tail")):
        continue
    key = f"{r['D']} {r['Delta'][:6]}"
    recs.append((key, r))
    if key not in states:
        name = r.get("state", "")
        near = [p for p in where.get(name, []) if os.path.dirname(p) == os.path.dirname(f)]
        same = near or where.get(name, [])
        if same:
            states[key] = same[0]

sys.path.insert(0, f"{CODE}/solver/inner_conv")
import numpy as np
import log_chain
import log_colloc

os.makedirs(SCRATCH, exist_ok=True)
cache = f"{SCRATCH}/p.json"
P = json.load(open(cache)) if os.path.exists(cache) else {}
for n, (key, source) in enumerate(sorted(states.items())):
    if key in P:
        continue
    local = f"{SCRATCH}/{n:03d}_{os.path.basename(source)}"
    with open(local, "wb") as out:
        out.write(git("show", f"origin/main:{source}"))
    M = int(np.load(local)["M"])
    g, p = log_colloc.exponent(key.split()[0], M, local, log_chain.Pieces)
    P[key] = p
    json.dump(P, open(cache, "w"))


def cone(r):
    return int(r["degrees"].split("+")[-1])


groups = collections.defaultdict(dict)
for key, r in recs:
    best = groups[key, r["M"]].get(cone(r))
    if best is None or r["tail_ratio"] < best["tail_ratio"]:
        groups[key, r["M"]][cone(r)] = r

with open(OUT, "w", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["D", "Delta", "p", "M", "cone_points", "tail_ratios", "decades_per_point", "need", "need_over_M"])
    for (key, M), v in sorted(groups.items(), key=lambda kv: (P.get(kv[0][0], 0), kv[0][1])):
        c = sorted(v)
        rate = need = ""
        if len(c) > 1 and c[-1] - c[0] >= 5:
            drop = math.log10(v[c[0]]["cone_tail"] / v[c[-1]]["cone_tail"]) / (c[-1] - c[0])
            rate = f"{drop:.2f}"
            if drop > 0.02:
                need = round(c[-1] + math.log10(v[c[-1]]["tail_ratio"]) / drop)
        D, delta = key.split()
        w.writerow([D, delta, f"{P[key]:.2f}" if key in P else "", M, " ".join(map(str, c)),
                    " ".join(f"{v[i]['tail_ratio']:.0e}" for i in c), rate, need, need and f"{need / M:.2f}"])

print(f"{len(recs)} records, {len(groups)} pairs of point and M, {len(P)} exponents")
bands = [(0, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0), (1.0, 9)]
for lo, hi in bands:
    s = [r for _, r in recs if lo <= cone(r) / r["M"] < hi]
    if s:
        print(f"cone points / M in [{lo}, {hi}): {len(s)} records, {sum(r['tail_ratio'] < 1 for r in s)} with tail ratio < 1")
groupsp = {"p below 8": lambda p: p is not None and p < 8, "p 8 to 25": lambda p: p is not None and 8 <= p < 25,
           "p 25 and up": lambda p: p is not None and p >= 25, "p not measured": lambda p: p is None, "all": lambda p: True}
for name, has in groupsp.items():
    for lo in (0.3, 0.75, 0.8, 1.0):
        s = [r["tail_ratio"] for key, r in recs if has(P.get(key)) and cone(r) >= lo * r["M"]]
        if s:
            print(f"{name}, cone points >= {lo} M: {len(s)} records, {sum(v >= 1 for v in s)} with tail ratio >= 1, largest {max(s):.1e}")
print(f"p measured for {sum(P.get(key) is not None for key, _ in recs)} of {len(recs)} records")
least = 0.5 if half else 1.0
bad = [(key, r["M"], cone(r), r["tail_ratio"]) for key, r in recs if cone(r) >= least * r["M"] and r["tail_ratio"] >= 1]
print(f"check: cone points >= {least} M gives tail ratio < 1: {'ok' if not bad else f'FAIL in {len(bad)} records'}")
for key, M, c, ratio in bad[:10]:
    print(f"  D {key} M {M} cone {c} ratio {ratio:.1e}")
sys.exit(1 if bad else 0)
