import sys, csv, time
sys.argv=[sys.argv[0], "--bg=/home/nathan/Source/out-ringcount/BG4RC"]
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import ring_resonance as RR
print(RR.KW.get("bg"))
sol = RR.Solution(4, RR.KW["bg"])
rows=[r for r in csv.DictReader(open("/home/nathan/Source/out-ringcount/rc_pairs.csv")) if r["D"] in ("3.200000","3.800000","3.600000")]
for r in rows:
    t=time.time()
    q = RR.ring_rotation(sol, float(r["D"]), (float(r["x"]), float(r["y"])), 1.0)
    print(r["D"], r["x"], "RT tr", r["trace"], "turns", r["turns"], "| map", q.get("tr"), q.get("turns"), q.get("rot"), "%.1fs"%(time.time()-t))
