"""a = (n/2)/min(1 - g0) on the past cone, for each solution and D of the cone data (smallest M of each); writes cone_a.csv"""
import csv, os, sys
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy")
os.environ["OUTER_CONE"] = "/home/nathan/Source/out-1332g/data/cone_data.csv"
import outer_patch as op
rows = list(csv.DictReader(open(os.environ["OUTER_CONE"])))
keys = {}
for r in rows:
    k = (r["solution"], r["D"])
    keys[k] = min(keys.get(k, 10**9), int(r["M"]))
out = []
for (sol, D), M in sorted(keys.items(), key=lambda kv: (int(kv[0][0]), float(kv[0][1]))):
    if M > 130:
        continue
    o = op.Outer(f"{D}:{M}:{sol}", 128)
    n1 = o.n - 1
    g0 = [float(n1 * (x - 1)) for x in o.b0]
    a = float(o.n / 2) / (1 - max(g0))
    out.append((sol, D, M, float(o.Delta), 1 - max(g0), a))
    print(*out[-1], flush=True)
w = csv.writer(open(sys.argv[1], "w"), lineterminator="\n")
w.writerow(["solution", "D", "M", "Delta", "min_1_minus_g0", "a"])
w.writerows(out)
