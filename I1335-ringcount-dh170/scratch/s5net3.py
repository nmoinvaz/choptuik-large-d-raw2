import sys, json
D = float(sys.argv[1]); n = int(sys.argv[2])
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import ring_count as RC, flow_rings as FR
M = FR.Metric(f"/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/s5_{D:g}_G1.npz")
found = RC.flow_net(M, n, 1e-4, 5000.0, 5.0)
out = []
for r in sorted(found, key=lambda r: r["X"]):
    print(f"D {D:g} X {r['X']:.7g} P {r['P']:.6g} turns {r['turns']:.5f} trace {r['trace']:.6g} rotation {r['rotation']} res {r['residual']:.0e}", flush=True)
    out.append({k: float(v) for k, v in r.items() if k != "nodes" and v is not None})
json.dump(out, open(f"/home/nathan/Source/out-ringcount/scratch/s5net3_{D:g}.json", "w"), default=float)
print("done", len(found), "index sum", sum(1 if r["trace"] < 2 else -1 for r in found))
