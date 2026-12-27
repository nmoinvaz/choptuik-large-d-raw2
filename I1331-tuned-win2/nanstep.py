# usage: nanstep.py base.npz p T  -> the same steps as `run` (chunks of 16), taken one at a time after t = T, to the first
# non-finite value: its cell (counted from the last cell up to the end), and the profile around the end one step before
import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

T = float(sys.argv[3])
one = nt.Engine.advance
last = {}


def advance(self, th, tl, chunk, stop=1e30):
    if th < T:
        return one(self, th, tl, chunk, stop)
    rows, status = [], 0
    for _ in range(chunk):
        keep = (self.s[:, :self.n].copy(), self.mu[:self.n].copy(), self.metric[1][0, :self.n].copy(),
                self.metric[2][0, :self.n].copy(), self.inside(), self.edge)
        th, tl, got, status = one(self, th, tl, 1, stop)
        rows += list(got)
        bad = np.nonzero(~np.isfinite(self.s[:, :self.n]).all(axis=0))[0]
        if bad.size or status in (1, 3):
            s, mu, b, al, ins, edge = keep
            print(f"t {th:.10f} status {status} end {edge:.6f}: cells up to the end {ins}, all {len(mu)}; non-finite now "
                  f"(counted from the last cell up to the end): {(bad - (ins - 1))[:12].tolist()} ({bad.size} cells)")
            print(" one step before: k = cells past the last cell up to the end")
            for i in list(range(ins - 60, ins - 12, 8)) + list(range(ins - 12, len(mu))):
                print(f"   k {i - ins + 1:4d} 2m/r {mu[i]:.6f} b {b[i]:.3e} alpha {al[i]:.3e} "
                      f"X {s[2, i]:+.3e} Pt {s[4, i]:+.3e}")
            raise SystemExit(0)
        if status:
            break
    return th, tl, np.array(rows), status


nt.Engine.advance = advance
meta = nt.evolve(sys.argv[1], float(sys.argv[2]), zeros=40, bh=0.8)[0]
print("no non-finite value:", meta["outcome"], meta["max_mu"])
