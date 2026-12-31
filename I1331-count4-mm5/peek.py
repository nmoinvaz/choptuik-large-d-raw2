"""Every eigenvalue of a --beyn file, inside its circle or not, and the singular values.

usage: peek.py WORKTREE BEYN_FILE
"""
import sys

import numpy as np

sys.path.insert(0, f"{sys.argv[1]}/solver/rt")
import rt_shoot_modes as m  # noqa: E402

n, cols, pts = (int(v) for v in np.fromfile(sys.argv[2], "<u8", 3))
a = np.fromfile(sys.argv[2], "<f8", offset=24).reshape(pts, 2 + 2 * n * cols)
rates = a[:, 0] + 1j * a[:, 1]
X = a[:, 2:].reshape(pts, cols, 2, n)
X = (X[:, :, 0] + 1j * X[:, :, 1]).transpose(0, 2, 1)
c = rates.mean()
ax, ay = (np.sqrt(2 * np.mean(q * q)) for q in ((rates - c).real, (rates - c).imag))
W = (-ax * (rates - c).imag / ay + 1j * ay * (rates - c).real / ax) / (1j * pts)
for label, sel in (("all points", slice(None)), ("every other point", slice(None, None, 2))):
    e, _, s = m.beyn(rates[sel], X[sel], W[sel] * (1 if sel == slice(None) else 2), 1e-9)
    print(f"{label}: singular values {' '.join(f'{v:.1e}' for v in s)}")
    for r in e:
        print(f"  {r.real:+.6f} {r.imag:+.6f}i, {abs(r - c):.3f} from the centre, radius {ax:.3f}")
