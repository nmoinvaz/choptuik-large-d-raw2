"""tab3.py: tab2.py's files, without solutions 4 and up above D 50 unless a start with another number of harmonics confirms them, and the reruns of hcsv/ with their column harmonics, into all_1228b/"""
import csv, glob, os, re, shutil
O = os.path.expanduser("~/Source/choptuik-coordinator-kit/n3/gp/outer/"); os.makedirs(O + "all_1228b", exist_ok=True); assert not os.listdir(O + "all_1228b"), "use a fresh folder"
first = {}                                                                                               # (solution, D) -> harmonics of the stored state behind the old rows
for l in [*open(O + "moreM/jobs.txt"), *open(O + "moreM/jobs67.txt")]:
    v = l.split(); first[v[0], f"{float(v[1]):.4f}"] = int(re.search(r"_M(\d+)_", v[3])[1])
new = {}
for f in glob.glob(O + "hcsv/*/*.csv"):
    r = next(csv.DictReader(open(f))); h = int(re.search(r"_h(\d+)_", f)[1]); new.setdefault((r["solution"], f"{float(r['D']):.4f}"), []).append({**r, "harmonics": h})
def write(name, r):
    with open(f"{O}all_1228b/{name}.csv", "w", newline="") as g: w = csv.DictWriter(g, list(r), lineterminator="\n"); w.writeheader(); w.writerow(r)
kept = out = 0; left = set()
for f in glob.glob(O + "all_1228/*.csv"):
    r = next(csv.DictReader(open(f))); k = r["solution"], f"{float(r['D']):.4f}"
    if int(k[0]) > 3 and float(k[1]) > 50:
        best = max(new.get(k, []), key=lambda q: q["harmonics"], default=None)
        if best is None or abs(float(r["two_p2"]) / float(best["two_p2"]) - 1) > 2e-3: out += 1; left |= {k}; continue
        r = {**r, "harmonics": first[k]}
    kept += 1; write(os.path.basename(f)[:-4], r)
n = 0
for k, v in new.items():
    for r in v: write(f"{k[0]}_{k[1]}_{r['M']}_h{r['harmonics']}", r); n += 1
print(kept, "old rows kept,", out, "left out at", len(left), "dimensions,", n, "reruns")
