import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

real = nt.Engine.advance
last = []
def advance(self, th, tl, chunk, stop=1e30):
    out = real(self, th, tl, chunk, stop)
    last.append((out[0], self.edge, self.n, out[3], len(out[2]), int(np.isfinite(self.s[:, :self.n]).all(axis=0).sum()),
                 self.inside()))
    return out
nt.Engine.advance = advance
try:
    nt.evolve("st/s1_K512.npz", float(sys.argv[1]), zeros=40, x0=1.075, log=None)
except ValueError as e:
    print("crash:", e)
print("t, end, cells, status, steps, finite cells, cells inside (last 5 looks)")
for row in last[-5:]:
    print(row)
