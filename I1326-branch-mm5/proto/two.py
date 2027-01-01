import sys, time
W = "/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv"
S, E = sys.argv[1:3]
sys.argv = ["x"]
sys.path.insert(0, W)
import miss_branch as b
import numpy as np

q = b.m.known(S)
for x, r in ((3.5, 1.2), (0.5, -2.4), (5.5, 2.4)):
    t = time.time(); pt = b.held_point(q, E, x, r); t1 = time.time() - t
    r_, w, A, a, Y, Z, g = pt
    t = time.time(); tried = list(b.starts(pt, S, 5, 1)); t2 = time.time() - t
    times = []
    for fam, size, Y2, Z2 in tried:
        t = time.time(); res = b.one_start((E, None, w, a, Y2, Z2)); times.append((time.time() - t, fam, size, res is None))
    times.sort(reverse=True)
    print(f"({x},{r}) walk {t1:.1f}s starts {len(tried)} built {t2:.1f}s solve total {sum(v[0] for v in times):.1f}s", [(round(v[0], 1), v[1], v[2], v[3]) for v in times[:4]], flush=True)
    t = time.time(); b.again((E, w, a, Y, Z)); print(f"again {time.time()-t:.1f}s")
    t = time.time(); b.recur(list(Y[0]), a, w, b.m.M, b.m.J); print(f"one recursion at 212 bits {time.time()-t:.3f}s", flush=True)
