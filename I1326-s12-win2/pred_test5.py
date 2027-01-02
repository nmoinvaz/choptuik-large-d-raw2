"""D 21 predicted from the series grid states of D 22 to 25, against the series grid state of D 21"""
import numpy as np, sys
sys.path.insert(0, "D:/Worktrees/choptuik-large-d/s12/solver/inner_conv")
import log_chain as ch, log_colloc as lc
G = "C:/Users/nathan/Source/out-s12/chain/grid/"
t, xr = lc.load(G + "s21.npz", ch.Pieces)
ry, rz, rl, rw = t.unpack(xr)
for ds in (("22", "23", "24"), ("22", "23", "24", "24.5", "25")):
    for keep in (1e-20, 1e-30):
        t.keep = keep
        x = lc.predict(t, [G + f"s{d}.npz" for d in ds]); g = t.gam.copy(); t.bends(g); t.join(x)
        y, z, l, w = t.unpack(x); f = t.res(x).h
        print(f"{ds} keep {keep:.0e}: fields {np.abs(y.h - ry.h).max():.1e} {np.abs(z.h - rz.h).max():.1e}, cone {np.abs(l.h - rl.h).max():.1e}, w {w.h[0] - rw.h[0]:+.1e}, residual fields {np.abs(f[:t.nf]).max():.1e} cone {np.abs(f[t.nf:t.size]).max():.1e}", flush=True)
