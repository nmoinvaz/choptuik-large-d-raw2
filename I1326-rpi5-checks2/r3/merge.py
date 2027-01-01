"""Merges results.jsonl files, later ones replacing earlier ones per (command, cwd), into OUT/results.jsonl."""
import json, os, sys
out, src = sys.argv[1], sys.argv[2:]
done = {}
for p in src:
    for l in open(p):
        d = json.loads(l); done[(d["command"], d["cwd"])] = d
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "results.jsonl"), "w").write("".join(json.dumps(d) + "\n" for d in done.values()))
print(len(done), "results from", len(src), "files")
