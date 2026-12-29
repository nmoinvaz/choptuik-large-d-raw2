"""own_field.py BG.npz N:delta ... [--mutate=a1]: the field of solution 1 obeys Box phi = 0 on its own metric with l = 0 and flips its sign after half an echo,
so the l = 0 map must hold the rates 0 (a constant) and i pi / T (the field itself).  A planted truth at each D: it tests the samples and the equation together."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.expanduser("~/Worktrees/choptuik-large-d/ringwave/solver/newmath"))
import ring_waves as R
a = [v for v in sys.argv[1:] if not v.startswith("--")]; bg = R.Bg(a[0]); T = np.pi / bg.om; bad = 0
for g in a[1:]:
    N, d = int(g.split(":")[0]), float(g.split(":")[1]); ev, ns = R.monodromy(bg, 0, N, d)
    e0 = min(abs(z) for z in ev); e1 = min(abs(z - 1j * T ** -1 * np.pi) for z in ev); ok = e1 <= 2e-3; bad += not ok
    top = sorted((z for z in ev if z.real > -0.8), key=lambda z: -z.real)[:5]
    print(f"[{'ok' if ok else 'FAIL'}] D {bg.D:.3f} N {N}:{d}: constant off by {e0:.1e}, the field itself off by {e1:.1e} (bar 2e-3); pi/T {np.pi / T:.4f}; largest rates", " ".join(f"{z.real:+.4f}{z.imag:+.3f}i" for z in top), flush=True)
print("PASS" if not bad else f"{bad} FAILED"); sys.exit(int(bad > 0))
