"""residual and distance of predicted starts at D 25 with three and four states"""
import sys, glob, numpy as np
sys.path.insert(0, "D:/Worktrees/choptuik-large-d/s12/solver/inner_conv")
import log_chain as ch, log_colloc as lc
C = "C:/Users/nathan/Source/out-s12/chain/"
name = lambda D, u0: f"{C}c12_D{D}_M105_N2x56+106_1.6_{u0}_n1.npz"
old = {"30": C + "c12b_D30_M97_N2x50+94_1.6_0.26_n1.npz", "28.4906": name("28.4906", "0.226"), "27": name("27", "0.195"), "26": name("26", "0.175")}
ref = glob.glob(C + "conv_D25_M105_N2x56+106_*.npz")
t, xr = lc.load(ref[0] if ref else name("25", "0.156"), ch.Pieces)
print("reference", ref[0] if ref else "c12 (1e-6 solve)", "period %.13f" % t.period(xr))
ry, rz, rl, rw = t.unpack(xr)
for ds in (("28.4906", "27", "26"), ("30", "28.4906", "27", "26")):
    for keep in (1e-36, 1e-20):
        t.keep = keep
        x = lc.predict(t, [old[d] for d in ds]); g = t.gam.copy(); t.bends(g); t.join(x)
        y, z, l, w = t.unpack(x); f = t.res(x).h
        print(f"{ds} keep {keep:.0e}: fields {np.abs(y.h - ry.h).max():.1e} {np.abs(z.h - rz.h).max():.1e}, cone {np.abs(l.h - rl.h).max():.1e}, w {w.h[0] - rw.h[0]:+.1e}, residual fields {np.abs(f[:t.nf]).max():.1e} cone {np.abs(f[t.nf:t.size]).max():.1e}", flush=True)
