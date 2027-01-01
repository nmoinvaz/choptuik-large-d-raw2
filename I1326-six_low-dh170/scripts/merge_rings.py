"""merge_rings.py OUT.csv IN.csv...: append the rows of IN files to OUT (repository flow_rings.csv), skipping rows whose (table, D, X) is there"""
import csv, sys
out = sys.argv[1]
have = list(csv.DictReader(open(out)))
head = list(have[0])
key = lambda r: (r["table"], r["D"], r["X"][:9])
seen = {key(r) for r in have}
new = []
for f in sys.argv[2:]:
    for r in csv.DictReader(open(f)):
        if key(r) not in seen:
            seen.add(key(r)); new.append(r)
with open(out, "a", newline="") as h:
    w = csv.DictWriter(h, head, lineterminator="\n")
    w.writerows(new)
print(len(new), "rows appended")
