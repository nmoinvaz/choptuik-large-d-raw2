import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt")
import rt_low
from rt_shoot import read
out = "/Users/nathan/Source/out-low4/s4walk"
near = [s for s in rt_low.states(out, 128) if s[0] > 4.65][:6]
rt_low.predict_split(near, 4.6, "split/o6_all.rts", rt_low.VAR["1/D"], 10**6)
a, b = read("split/o6_all.rts")[1][0], read("pred/o6.rts")[1][0]
M, d = 128, np.abs(a - b)
print([x for x, _ in near], "max", d.max(), "at", d.argmax(), "mu", a[-1], b[-1], "parts", len(read("pred/o6.rts")[1]))
for h in read("pred/o6.rts")[0].items(): print(h)
