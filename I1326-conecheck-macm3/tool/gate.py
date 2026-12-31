"""gate.py RUN.jsonl D M CONE STORED within|differs [--mutate=shift]

within: the solve of this D, M and cone-point count is solved and its period is within 1e-8 of the stored one (the tail
ratio is printed, not judged). differs: it is not solved, or its period is more than 1e-8 from the stored one (the control). Exit 0 when so.
--mutate=shift adds 1e-6 to the period of a solve that is within, and takes the difference from one that differs: both
must then exit 1."""
import json
import sys

a = [v for v in sys.argv[1:] if not v.startswith("--")]
path, D, M, cone, stored, mode = a
r = [v for v in map(json.loads, open(path)) if v["D"] == D and v["M"] == int(M) and v["degrees"].endswith("+" + cone)][-1]
d = float(r["Delta"]) - float(stored)
if "--mutate=shift" in sys.argv:
    d = d + 1e-6 if mode == "within" else 0.0
    r["ok"] = True
q = r.get("tail_ratio")
if mode == "within":
    good = r["ok"] and abs(d) < 1e-8
else:
    good = not r["ok"] or abs(d) > 1e-8
print(f"{'ok  ' if good else 'FAIL'} D {D} M {M} cone {cone} ({mode}): {r['Delta']}, minus stored {d:+.2e}, solved {r['ok']}, tail ratio {q}")
sys.exit(not good)
