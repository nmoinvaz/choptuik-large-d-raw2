"""endcmp.py X0 P OUT.npz T...: solution 2 (E = 1e-5, K from the env, default 1024) from X0, stepping onto each time T; keeps the cells' radii,
X, Pt and 2m/r there, margin included, and the number of cells up to the end."""
import os
import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

x0, p, out, at = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], [float(v) for v in sys.argv[4:]]
real = nt.Engine.advance
kept = {}


def advance(self, th, tl, chunk, stop=1e30):
    got = real(self, th, tl, chunk, stop)
    if chunk > 1 and got[3] == 0 and stop < 1e29:
        i = len(kept) // 5
        n = self.n
        kept.update({f"t{i}": got[0], f"r{i}": self.r[:n].copy(), f"s{i}": self.s[:, :n].copy(), f"mu{i}": self.mu[:n].copy(),
                     f"in{i}": self.inside()})
    return got


nt.Engine.advance = advance
meta = nt.evolve(f"st/s2_K{os.environ.get('CMPK', '1024')}.npz", p, E=1e-5, zeros=40, x0=x0, at=at + [2.0], chunk=int(os.environ.get("CMPC", "16")))[0]
np.savez(out, **kept)
print(x0, meta["outcome"], meta["why"], meta["t_end"], "kept", len(kept) // 5)
