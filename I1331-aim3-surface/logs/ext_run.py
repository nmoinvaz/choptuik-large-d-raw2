"""solution 3 itself, p = 0, from the series' data: uncut and cut runs at several margins; where 2m/r passes 0.15"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
s = T.Series("cone/s3_zero.txt.series.npz")
t0 = T.central_zero(s, 2 * np.pi / s.f.w)
r, phi, R1, x1, c1 = T.cone_of(s, 600, xe=1.4, tau0=t0)
R = np.load('refs/refs3_J80.npz')
f = AT._flow(80)


def watch(F, cutting=True):
    """radius (in R1) and u (in R1) where 2m/r first passes 0.15"""
    ls = u = 0.0
    G = F.copy()
    margin = watch.margin
    while True:
        G1, ls1, u1, mu = f.step(G, ls, u, f.dt)
        if not np.isfinite(mu).all():
            return "nan"
        if mu.max() > 0.15:
            return f"2m/r passes 0.15 at u {u * margin:.4f} R1, r {f.x[mu.argmax()] * np.exp(ls) * margin:.4f} R1, edge {np.exp(ls) * margin:.4f} R1"
        if np.exp(ls) < 1e-3 or u * margin > 1.5:
            return f"never (edge {np.exp(ls) * margin:.2e} R1 at u {u * margin:.4f} R1)"
        G, ls, u = G1, ls1, u1


for margin in (1.02, 1.1, 1.2, 1.4):
    H = AT.OS.at(np.array([r, phi]), phi, R1 * f.x * margin)
    H = H - H[0]
    H *= np.sign(f.D20 @ H)
    watch.margin = margin
    run = AT.evolve(f, H, AT.CUT)
    print(f"margin {margin}: {run['why']} at u {run['end'] * margin:.5f} R1, top {run['top']:.3f}, {len(run['zeros'])} zeros; uncut: {watch(H)}", flush=True)
