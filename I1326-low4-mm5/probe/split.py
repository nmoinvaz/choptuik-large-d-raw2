import sys
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt")
import rt_low
out = "/Users/nathan/Source/out-low4/s4walk"
D = float(sys.argv[1])
known = [s for s in rt_low.states(out, 128) if s[0] > D]
near = sorted(known, key=lambda s: s[0])[:int(sys.argv[2])]
rt_low.predict_split(near, D, sys.argv[4], rt_low.VAR["1/D"], int(sys.argv[3]))
print([d for d, _ in near])
