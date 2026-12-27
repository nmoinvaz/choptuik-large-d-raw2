"""pickab.py SCAN.json P: the neighbouring black hole and no deep collapse in the scan whose middle is nearest P, as
"bh_p other_p"; nothing if the scan has no change."""
import json
import sys

runs = sorted({v[0]: v[1] for v in json.load(open(sys.argv[1]))["runs"] if v[1] != "undecided"}.items())
turns = [(abs(0.5 * (p + q) - float(sys.argv[2])), p, a, q) for (p, a), (q, b) in zip(runs, runs[1:]) if a != b]
if turns:
    _, p, a, q = min(turns)
    print(*((p, q) if a == "bh" else (q, p)))
