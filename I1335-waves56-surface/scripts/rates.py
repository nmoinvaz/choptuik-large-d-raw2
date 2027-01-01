import sys, re, glob, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import waves_higher as W
sys.argv = argv
for s in ("s5_4", "s5_4.2", "s5_4.5", "s5_4.8", "s5_5", "s5_5.35", "s6_4", "s6_4.1", "s6_4.2", "s6_4.3", "s6_4.5", "s6_4.7", "s6_5", "s6_5.25"):
    sol, D = int(s[1]), float(s.split("_")[1])
    h = float(np.load("C:/Users/nathan/Source/out-waves56/tab/%s.npz" % s)["h"])
    rays = []
    base = "C:/Users/nathan/Source/out-waves56/logs/"
    import os
    for line in open(base + ("ms_%s_18.log" % s if os.path.exists(base + "ms_%s_18.log" % s) else "ms_%s.log" % s)):
        m = re.search(r"turns \((.*?)\) trace \((.*?)\)", line)
        if m:
            rays.append([complex(g) for g in m.groups()])
    t, tr = min(rays, key=lambda r: abs(r[0].imag))
    try:
        he = W.half_echo_of(sol, D)
    except Exception as e:
        he = float("nan")
    print("%-8s h %.6f stored %.6f turns %.4f %+.5fi |tr| %.0f rate l=8 %+.4f 16 %+.4f 32 %+.4f" % (s, h, he, t.real, t.imag, abs(tr), *(W.ring_rate(D, l, h, t.imag, tr) for l in (8, 16, 32))))
