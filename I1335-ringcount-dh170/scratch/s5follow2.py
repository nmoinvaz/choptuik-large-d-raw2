import sys, json
sys.argv = [sys.argv[0]]
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/ringcount/solver/newmath")
import numpy as np, ring_count as RC, flow_rings as FR
MET = "/home/nathan/Worktrees/choptuik-large-d-raw2/ringturn/I1326-five_low-dh370/met/"
Ds = [3.7, 3.69, 3.66, 3.63, 3.6, 3.567, 3.5]
seg = 32
start = [(0.004559059919, 282.1619373), (0.004824249824, 338.0715123), (0.01968924664, 120.3894865), (0.02046433381, 113.4341974)]
br = [[] for _ in start]      # (D, nodes)
out = []
for D in Ds:
    name = f"{D:g}"
    M = FR.Metric(MET + f"s5_{name}_G1.npz")
    for i, h in enumerate(br):
        if not h:
            ln = RC.flow_nodes(M, start[i], seg)
        elif len(h) == 1:
            ln = h[-1][1].copy()
        else:
            (D1, l1), (D2, l2) = h[-1], h[-2]
            ln = l1 + (l1 - l2) * (D - D1) / (D1 - D2)
        r = RC.flow_solve(M, ln)
        if r is None and len(h) >= 1:
            r = RC.flow_solve(M, h[-1][1].copy())
        if r is None:
            print(D, i, "FAILED", flush=True); continue
        br[i].append((D, r["nodes"]))
        row = {k: v for k, v in r.items() if k != "nodes"}; row.update(D=D, branch=i)
        out.append(row)
        print(f"D {D} b{i} X {r['X']:.6g} P {r['P']:.5g} turns {r['turns']:.5f} trace {r['trace']:.6g} f {r['f']:.4f} rot {r['rotation']} res {r['residual']:.0e} xmin {r['xmin']:.5f}", flush=True)
    json.dump(out, open("s5follow2.json", "w"), indent=1)
