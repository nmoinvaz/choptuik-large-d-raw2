import numpy as np, sys, csv, math
from scipy.special import loggamma
from cssnp import back, miss
def V(B, r, nu, K=None):
    """the miss without its zero at nu = 0, over the flat one; real for real nu"""
    nu = np.asarray(nu, complex).ravel(); K = K or len(B[3])
    return miss(B, r, nu, K) * 2 * np.exp(loggamma(nu / 2 + 1) + loggamma((nu + 1) / 2)) / nu
def wind(B, r, path):
    """turns of V along a closed path, halving until the angle moves by < 0.7"""
    v = V(B, r, path)
    for _ in range(12):
        d = np.angle(np.roll(v, -1) / v); bad = np.where(np.abs(d) > 0.7)[0]
        if not len(bad): return d.sum() / 2 / math.pi, path, v
        mid = (path[bad] + np.roll(path, -1)[bad]) / 2
        path = np.insert(path, bad + 1, mid); v = np.insert(v, bad + 1, V(B, r, mid))
    raise RuntimeError("winding")
def box(x0, x1, y, n=60):
    a = np.linspace(-y, y, n) + 0j
    return np.r_[x1 + 1j * a[:-1].real, (np.linspace(x1, x0, n)[:-1]) + 1j * y, x0 - 1j * a[:-1].real, np.linspace(x0, x1, n)[:-1] - 1j * y]
if __name__ == "__main__":
    roots = [float(x["r"]) for x in csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/count/solver/newmath/no_echo_phase.csv"))][:22]
    print([round(r, 4) for r in roots])
    K = 400
    for r in np.r_[0.01, 0.5, 0.9, [(a + b) / 2 for a, b in zip(roots, roots[1:])]]:
        B = back(r, K); top = r * r / 4 + 6
        w = wind(B, r, box(0.0, top, 12 + r * r / 2))[0]
        ax = 1j * np.linspace(-40, 40, 1601); v = V(B, r, ax)
        print(f"r {r:.4f} below {sum(q < r for q in roots)} winding {w:.6f}  largest |V| on the axis {np.abs(v).max():.3g} least {np.abs(v).min():.3g} at {ax[np.abs(v).argmin()]}", flush=True)
