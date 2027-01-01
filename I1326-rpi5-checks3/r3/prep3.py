"""seed a results store with the r2 results of every row whose script did not change"""
import csv, json, os, subprocess
O = "/home/nathan/Source/out-checks3"
changed = {os.path.basename(f) for f in subprocess.check_output(["git", "diff", "--name-only", "5203ef240", "HEAD"], text=True).split()
           if f.endswith(".py")}
done = {}
for l in open(f"{O}/r2/results.jsonl"):
    d = json.loads(l)
    done[(d["command"], d["cwd"])] = d
kept = {k: d for k, d in done.items() if not any(os.path.basename(w) in changed for w in k[0].split())}
with open(f"{O}/r3/results.jsonl", "w") as fh:
    fh.writelines(json.dumps(d) + "\n" for d in kept.values())
print(len(changed), "changed scripts;", len(done), "stored results,", len(kept), "kept,", len(done) - len(kept), "dropped;",
      round(sum(float(d["seconds"] or 0) for k, d in done.items() if k not in kept)), "s was their last run")
