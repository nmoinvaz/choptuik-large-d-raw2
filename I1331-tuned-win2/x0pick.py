"""x0pick.py X0 P OUT: solution 2 (E = 1e-5, K = 1024) with the end started at X0; at every look of 16 steps, the largest
2m/r over every cell (margin included) and over the cells 32 or more inside the end. Writes OUT (json)."""
import json
import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

x0, p, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
real = nt.Engine.advance
looks = []


def advance(self, th, tl, chunk, stop=1e30):
    before = self.edge
    got = real(self, th, tl, chunk, stop)
    if chunk == nt.CHUNK:
        edge = self.edge if 0 <= self.edge <= before else before
        far = max(int(np.searchsorted(self.r[:self.n], edge, side="right")) - nt.BH_DEPTH, 1)
        mu = np.where(np.isfinite(self.mu[:self.n]), self.mu[:self.n], -1.0)
        looks.append((got[0], float(mu.max()), float(mu[:far].max()), edge))
    return got


nt.Engine.advance = advance
meta, zs, snaps, hist, centre, fixed = nt.evolve("st/s2_K1024.npz", p, E=1e-5, zeros=40, x0=x0)
M = hist[:, 1] / hist[:, 6]
first = lambda mask: int(np.nonzero(mask)[0][0]) if mask.any() else None
a = np.array(looks)
i_any, i_deep, i_low = first(a[:, 1] >= 0.5), first(a[:, 2] >= 0.5), first(M < 1.0 / nt.FALL)
ends = [i for i in (i_deep, i_low) if i is not None]
passes = bool(ends) and (i_any is None or i_any >= min(ends))
at = lambda i: None if i is None else (float(a[i, 0]), float(a[i, 3]))
json.dump(dict(x0=x0, p=p, passes=passes, outcome=meta["outcome"], why=meta["why"], t_end=meta["t_end"], end=meta["end"],
               looks=len(looks), any_cell=at(i_any), deep_cell=at(i_deep), M_low=at(i_low),
               largest_all=float(a[:, 1].max()), largest_deep=float(a[:, 2].max()), m_left=float(M[np.isfinite(M)][-1]),
               least_m_left=float(np.nanmin(M)), smin_deep=meta["smin_deep"]), open(out, "w"), indent=1)
