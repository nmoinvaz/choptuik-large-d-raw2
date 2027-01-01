import sys
W = "/Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv"
S, E, O = sys.argv[1:4]
sys.argv = ["x", "--trials=1", "--procs=1"]
sys.path.insert(0, W)
import miss_branch as b

b.NUMBERS, b.SIZES_LN = (3.5,), (1.2,)
print(b.scan(S, E, O + "/one.csv", O + "/one_roots.csv"))
print(b.bound(S, E, O + "/one_bound.csv"))
