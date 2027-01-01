import sys, time
k, M, bits = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
sys.argv = ["x"]
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv")
import miss_share as m
S = "/Users/nathan/Source/out-branch/law/states"
t = time.time()
J, w, out = m.shares(S, k, M, bits=bits or None)
print("solution", k, "M", M, "bits", bits, "J", J, [(N, round(s, 5), sense, "%.1e" % g) for N, s, sense, _, g in out], "formula %.4f" % m.formula(f"{S}/n{k}.txt"), "seconds", round(time.time() - t), flush=True)
