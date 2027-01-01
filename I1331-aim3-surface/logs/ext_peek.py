"""the series' own cone out to 1.65 R1 (on two J of the series) against the rational continuation of the state"""
import sys
import numpy as np
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
out = {}
for tag, path in (("J330", "cone/s3_zero.txt.series.npz"), ("J290", "cone/s3_M41_J290.txt.series.npz")):
    s = T.Series(path)
    delta = 2 * np.pi / s.f.w
    t0 = T.central_zero(s, delta)
    print(tag, "lapse's range v <= %.4f" % s.f.v[-1], flush=True)
    for xe in (1.2, 1.4, 1.65):
        try:
            r, phi, R1, x1, c1 = T.cone_of(s, 600, xe=xe, tau0=t0)
        except Exception as e:
            print(tag, "xe", xe, type(e).__name__, e)
            continue
        out[tag, xe] = (r, phi, R1)
        print(tag, "xe", xe, "done", flush=True)
R = np.load("refs/refs3_J80.npz")
f = AT._flow(80)
for margin in (1.02, 1.2, 1.4, 1.6):
    F = AT.start(R, f, 3, 1, 0.0, margin)
    y = f.x * margin
    line = f"margin {margin}:"
    for tag in ("J330", "J290"):
        keys = [k for k in out if k[0] == tag and k[1] >= margin]
        if not keys:
            continue
        r, phi, R1 = out[min(keys, key=lambda k: k[1])]
        H = AT.OS.at(np.array([r, phi]), phi, R1 * y)
        H = H - H[0]
        H *= np.sign(f.D20 @ H)
        d = np.abs(F - H)
        line += f"  {tag}: inside the cone {d[y <= 1].max():.1e}, outside {d[y > 1].max():.1e}"
        np.save(f"ext_{tag}_{margin}.npy", H)
    print(line)
    if "ext_J330" and ("J330", 1.65) in out:
        H = np.load(f"ext_J330_{margin}.npy")
        r_ = AT.evolve(f, H, AT.CUT)
        print(f"   series data, p = 0: {r_['why']} at u {r_['end']:.5f} (times margin {r_['end'] * margin:.5f}), top {r_['top']:.3f}, {len(r_['zeros'])} zeros, "
              f"2m/r at start {f.rhs(H)[2].max():.4f}")
