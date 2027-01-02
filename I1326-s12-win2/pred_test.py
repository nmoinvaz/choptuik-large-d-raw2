"""the predicted start at D 25 against the solved state there: which part is off"""
import os, sys, numpy as np
sys.path.insert(0, "D:/Worktrees/choptuik-large-d/s12/solver/inner_conv")
import log_chain as ch, log_colloc as lc
C = "C:/Users/nathan/Source/out-s12/chain/"
name = lambda D, u0: f"{C}c12_D{D}_M105_N2x56+106_1.6_{u0}_n1.npz"
old = {"28.4906": name("28.4906", "0.226"), "27": name("27", "0.195"), "26": name("26", "0.175")}
t, xt = lc.load(name("25", "0.156"), ch.Pieces)
sy, sz, sl, sw = t.unpack(xt)
gam = t.gam.copy()
def report(label, x):
    t.bends(gam); t.join(x); y, z, l, w = t.unpack(x); f = t.res(x).h
    print(f"{label}: fields {np.abs(y.h - sy.h).max():.1e} {np.abs(z.h - sz.h).max():.1e} (size {np.abs(sy.h).max():.1e} {np.abs(sz.h).max():.1e}), cone {np.abs(l.h - sl.h).max():.1e}, w {w.h[0] - sw.h[0]:+.1e}, residual fields {np.abs(f[:t.nf]).max():.1e} cone {np.abs(f[t.nf:t.size]).max():.1e}", flush=True)
report("solved", xt)
var = lc.var
for label, ds, v in (("ln(D-3), 28.49 27 26", ("28.4906", "27", "26"), var), ("ln(D-3), 27 26", ("27", "26"), var), ("ln(D-3), 26", ("26",), var),
                     ("1/(D-2), 28.49 27 26", ("28.4906", "27", "26"), lambda D: 1 / (float(D) - 2))):
    lc.var = v
    x = lc.predict(t, [old[d] for d in ds])
    g2 = t.gam.copy()
    print(f"{label}: gam differs from the solved state's by {np.abs(g2 - gam).max():.1e}", flush=True)
    t.bends(g2); y, z, l, w = t.unpack(x); t.join(x); f = t.res(x).h
    print(f"{label}: on its own bends: residual fields {np.abs(f[:t.nf]).max():.1e} cone {np.abs(f[t.nf:t.size]).max():.1e}, w {w.h[0] - sw.h[0]:+.1e}", flush=True)
    report(label, x)
