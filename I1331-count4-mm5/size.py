"""points plan.py's rule asks for, and what each ellipse holds: size.py STATE WORKTREE ZEROS re,a,b ..."""
import runpy
import sys

import numpy as np

state, tree, zeros, specs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
sys.argv = ["plan.py", state, tree, "0", "0", f"--zeros={zeros}"]
ns = runpy.run_path("plan.py")
for spec in specs:
    c, a, b = (float(v) for v in spec.split(","))
    n, d = ns["need"](c, a, b)
    h = a * np.sqrt(1 - (0.52 / b) ** 2)
    print(f"ellipse {spec}: left {c - a:.3f}, holds re {c - h:.4f}..{c + h:.4f}, points {n}, nearest {d:.3f}")

# the phase step the poles and the given zeros alone would make, their signs kept
pts, t = None, np.linspace(0, 2 * np.pi, 40001)[:-1]
S = [(w, -m) for w, m in ns["W"].items()] + [(w, 1) for w in ns["Z"]]
for spec in specs:
    c, a, b = (float(v) for v in spec.split(","))
    w = c + a * np.cos(t) + 1j * b * np.sin(t)
    dw = -a * np.sin(t) + 1j * b * np.cos(t)
    f = sum(m * dw / (w - p) for p, m in S).imag
    print(f"ellipse {spec}: singular part of d arg/dt up to {np.abs(f).max():.1f}; points for a step of 1: {int(np.ceil(2 * np.pi * np.abs(f).max()))}")
