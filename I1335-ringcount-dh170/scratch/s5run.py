import sys, json
Ds = [float(a) for a in sys.argv[1].split(",")]
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import ring_count as RC
met = lambda D: f"/home/nathan/Source/out-ringcount/met10/s5_{D:g}_G1.npz"
seeds = [(0.004559059919, 282.1619373), (0.01968924664, 120.3894865), (0.004824249824, 338.0715123), (0.020464, 0.0)]
# fourth seed: the partner found at 3.69 is refound by the net; use three seeds and nets
seeds = seeds[:3] + [(0.02046433, 113.434)]
rows = RC.flow_follow(met, Ds, seeds, {}, log=lambda s: print(s, flush=True))
json.dump(rows, open("/home/nathan/Source/out-ringcount/scratch/s5run.json", "w"), default=float)
