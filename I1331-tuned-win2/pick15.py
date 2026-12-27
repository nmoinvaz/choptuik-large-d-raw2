"""pick15.py SCAN.json: the neighbouring black hole and no deep collapse in the scan whose middle is nearest the p* of
step .3, as "bh_p other_p"."""
import json
import sys

runs = sorted({v[0]: v[1] for v in json.load(open(sys.argv[1]))["runs"] if v[1] != "undecided"}.items())
turns = [(abs(0.5 * (p + q) - 0.00018611253163669568), p, a, q) for (p, a), (q, b) in zip(runs, runs[1:]) if a != b]
_, p, a, q = min(turns)
print(*((p, q) if a == "bh" else (q, p)))
