import csv
W = "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath/"
lead = [r for r in csv.DictReader(open(W + "waves_higher_lead56.csv")) if r["rank"] == "1" and not r.get("xs")]
ring = {(r["solution"], r["l"], float(r["D"])): r for r in csv.DictReader(open(W + "waves_higher_ringrates56.csv"))}
def cell(k, dxi, diss):
    for r in lead:
        if (r["solution"], r["l"], float(r["D"])) == k and float(r["dxi"]) == dxi and float(r["diss"]) == diss:
            return "%+.3f, %.3f" % (float(r["re"]), float(r["im_folded"]))
    return ""
print("| solution | D | l | ring formula | step 0.01 | step 0.0075 | damping 3000, step 0.01 | 3000, step 0.0075 | 10⁴, step 0.01 |")
print("|---:|---:|---:|---|---|---|---|---|---|")
for k in sorted({(r["solution"], r["l"], float(r["D"])) for r in lead}, key=lambda k: (k[0], k[2], int(k[1]))):
    f = ring.get(k)
    print("| %s | %g | %s | %s | %s |" % (k[0], k[2], k[1], "%+.3f, %.3f" % (float(f["re"]), float(f["im_folded"])) if f else "",
          " | ".join(cell(k, *g) for g in ((0.01, 1000), (0.0075, 1000), (0.01, 3000), (0.0075, 3000), (0.01, 10000)))))
