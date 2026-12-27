"""colloc_pairs.py D j: all eigenvalues with Re > -3.2 of no_echo_colloc's collocation, at M = 40 and 48 and X = 1.08 and 1.04, that agree between M and between X to 1e-5 (the complex ones listed)."""
import sys
sys.path.insert(0, "~/wwinding/solver/newmath")
D, j = float(sys.argv[1]), int(sys.argv[2]); sys.argv = sys.argv[:1]
import numpy as np
import no_echo_colloc as nc
n = D - 2; Ns = nc.pl.roots(n, 1 + j); Ns = Ns if min(abs(v - (n + 1) / 2) for v in Ns) < 1e-6 else [(n + 1) / 2] + Ns
Nj = Ns[j] + (1e-4 if abs(Ns[j] - round(Ns[j])) < 1e-6 else 0)
La = nc.modes(n, Nj, 40, 1.08)[2]; Lb = nc.modes(n, Nj, 48, 1.08)[2]; Lc = nc.modes(n, Nj, 48, 1.04)[2]
out = []
for a in Lb:
    if a.real > -3.2 and a.imag >= -1e-9:
        e = np.abs(La - a).min(); eX = np.abs(Lc - a).min()
        out.append((a, e, eX))
out.sort(key=lambda v: -v[0].real)
print(f"D {D:g} j {j}: all eigenvalues with Re > -3.2 and Im >= 0 at M 48, X 1.08; change against M 40 and against X 1.04")
for a, e, eX in out: print(f"   {a.real:+.7f} {a.imag:+.7f}i   dM {e:.1e}  dX {eX:.1e}  {'agrees' if max(e, eX) < 1e-5 * max(1, abs(a)) else 'moves'}")
