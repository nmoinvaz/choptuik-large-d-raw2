import json, sys, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt")
import cone_defect as cd
st = json.load(open("/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt/data/exist2_orbit.json"))
t0 = time.time()
for j, nd, K, win, Fq, FW in cd.walk(st, 3):
    print(j, nd.N, K, len(Fq), len(Fq[0]), f"{time.time()-t0:.1f}s", flush=True)
print(st["T"][:20], st["Nw"], st["P"])
