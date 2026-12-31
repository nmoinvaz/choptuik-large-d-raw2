import json, re
p = "s4walk/walk.jsonl"
recs = [json.loads(s) for s in open(p)]
n = 0
for r in recs:
    if r.get("seconds") == 0.0 and r.get("log"):
        t = re.findall(r"; (\d+) s$", open("s4walk/" + r["log"]).read(), re.M)
        if t: r["seconds"] = float(t[-1]); n += 1
open(p, "w").write("".join(json.dumps(r) + "\n" for r in recs))
print(n, "records filled")
