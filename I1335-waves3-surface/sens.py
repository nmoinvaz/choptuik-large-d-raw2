# the end and the limit of solution 2 with one l = 64 rate replaced by the damping 100 run's: sens.py RATES.csv RUN.csv OUT.csv
import csv, sys
rates, run, out = sys.argv[1:]
new = next(r for r in csv.DictReader(open(run)) if r["rank"] == "1")
rows = list(csv.reader(open(rates)))
h = rows[0]
hit = 0
for r in rows[1:]:
    if (r[h.index("solution")], r[h.index("l")], r[h.index("D")], r[h.index("rank")]) == ("2", "64", "3.80625", "1"):
        r[h.index("re")], r[h.index("im_folded")], hit = new["re"], new["im_folded"], hit + 1
assert hit == 1
csv.writer(open(out, "w", newline="")).writerows(rows)
