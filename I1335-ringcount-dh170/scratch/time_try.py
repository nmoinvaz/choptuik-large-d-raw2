import sys, time, math
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import ring_count as RC, flow_rings as FR
M = FR.Metric("/home/nathan/Source/out-ringcount/met10/s5_3.6_G1.npz")
for X, P in ((0.004, 400.0), (0.005, 300.0), (0.003, 600.0)):
    t = time.time()
    r = RC.flow_solve(M, RC.flow_nodes(M, (X, P), 16, nsteps=640), nsteps=640)
    print(f"try X {X} P {P}: {time.time()-t:.1f} s, found {bool(r)}", flush=True)
