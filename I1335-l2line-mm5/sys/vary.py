# one change of the shooting program at a time, at one state: vary.py STATE RE,IM VARIANT...
import sys, time
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/l2line/solver/newmath")
import l2_line as L

path, g = sys.argv[1], complex(*map(float, sys.argv[2].split(",")))
Base = L.cone_match_bg.Background
for name in sys.argv[3:]:
    div, over = 1, {}
    for kv in name.split(","):
        k, v = kv.split("=")
        if k == "march":
            div = float(v)
        elif k != "base":
            over[k] = float(v) if "." in v or "e" in v else int(v)
    class Fine(Base):
        def __init__(p, path, h):
            super().__init__(path, h=h / div)
    L.cone_match_bg.Background = Fine
    Fine.XC, Fine.UC = Base.XC, Base.UC
    t0 = time.time()
    bg, radius, nodes = L.background(path)
    a, _ = L.settings(radius, 8 if bg.D > 16 else 10, bg.D)
    a.update(over)
    lam, step, dip, res, sig, _, _ = L.solve(bg, a, g)
    print(f"D {bg.D:.4f} {name:14s} {lam.real:+.9f} {lam.imag:+.9f}i step {step:.0e} dip {dip:.1e} h {bg.h:.1e} nodes {nodes:.1e} radius {radius} {time.time() - t0:.0f} s", flush=True)
