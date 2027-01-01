import sys, json, os
Ds = [float(a) for a in sys.argv[1].split(",")]
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import ring_count as RC
RAW = "/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/"
def met(D):
    p = f"/home/nathan/Source/out-ringcount/met10/s5_{D:g}_G1.npz"
    return p if os.path.exists(p) else RAW + f"s5_{D:g}_G1.npz"
seeds = [(0.00562683, 261.13), (0.00574061, 270.96)]
rows = RC.flow_follow(met, Ds, seeds, {}, log=lambda s: print(s, flush=True))
json.dump(rows, open("/home/nathan/Source/out-ringcount/scratch/s5up2.json", "w"), default=float)
