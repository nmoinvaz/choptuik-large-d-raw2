import sys, math, numpy as np
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/flow6/solver/newmath")
argv, sys.argv = sys.argv[1:], ["flow_period.py", "center", "--bin=/Users/nathan/Source/out-flow6/bin/flow_period"]
import flow_period as fp
for p in argv:
    D, h, u, F, t = fp.center(p)
    n = len(u)
    # F is odd under a half period, so the integral of F in Fourier space is exact for the sampled F
    c = np.fft.rfft(F)
    k = np.arange(len(c)) * math.pi / h
    c[1:] /= 1j * k[1:]
    c[0] = 0
    P = np.fft.irfft(c, 8 * n) * 8
    size = np.ptp(P) / 2
    d = np.diff(np.r_[F, F[:2]])
    ext = int(np.sum(np.diff(np.sign(d)) != 0))
    q2 = t[:, 3]
    clock = np.r_[t[:, 0], h]
    g = 1 - np.r_[q2, q2[0]]
    w = (g[1:] + g[:-1]) @ np.diff(clock) / 2
    J = (D - 2) * h / (2 * w) - (D - 2) / 2
    mins = int(np.sum((q2[1:-1] < q2[:-2]) & (q2[1:-1] <= q2[2:]) & (q2[1:-1] < .5)))
    print(f"{p.split('/')[-1]}: D {D:g} h {h:.8f} size {size:.9f} F max {np.abs(F).max():.4f} sign changes per period {int(np.sum(np.diff(np.sign(np.r_[F, F[0]])) != 0))} extrema of F per period {ext} minima of q^2 per half period {mins} largest q^2 {q2.max():.8f} J {J:.3f}")
