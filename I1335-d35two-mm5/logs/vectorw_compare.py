"""wave_second_vector*.csv against the tables of vector_waves.py on branch wip/i1335-vectorw (run from the worktree root)."""
import csv, io, subprocess

REV = "b9b12e14e"


def show(f):
    text = subprocess.check_output(["git", "show", "%s:solver/newmath/%s" % (REV, f)]).decode()
    return list(csv.DictReader(io.StringIO(text)))


mine = {(r["field"], float(r["D"]), float(r["l"])): float(r["re"])
        for r in csv.DictReader(open("solver/newmath/wave_second_vector.csv"))}
ends = list(csv.DictReader(open("solver/newmath/wave_second_vector_ends.csv")))
for name, field in (("vector_waves_rates.csv", "vector"), ("vector_waves_test.csv", "test")):
    diffs = []
    for r in show(name):
        k = (field, float(r["D"]), float(r["l"]))
        if r["rank"] == "1" and k in mine:
            diffs.append((abs(mine[k] - float(r["re"])), k[1], k[2], mine[k], float(r["re"])))
    worst = max(diffs)
    print("%s: %d rows in common, largest difference %.4f at D %g l %g (%.6f against %.6f)" % ((name, len(diffs)) + worst))
worst = 0.0
for r in show("vector_waves_ends.csv"):
    for e in ends:
        if (e["field"], e["l"]) == (r["type"], r["l"]):
            gap = abs(float(e["growth_ends"]) - float(r["D_end_linear"]))
            worst = max(worst, gap)
            print("%-6s l=%-2s ends %s here, %s there" % (r["type"], r["l"], e["growth_ends"], r["D_end_linear"]))
print("largest difference of the ends %.4f (theirs is linear between two D)" % worst)
