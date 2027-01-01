import sys, time, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
sys.argv = argv
np.seterr(all="ignore")
G = [(0.1848 + 0.0908j, -0.2331 - 0.6377j), (0.1754 + 0.0563j, -0.2577 - 0.5140j), (0.1708 + 0.0258j, -0.2552 - 0.3001j)]
G += [(x.conjugate(), y.conjugate()) for x, y in G]
bg = M.Bg(argv[1], terms=24)
T = bg.Delta / 2
got = []
t = time.time()
for k in range(8):
    for x, y in G[:6:1]:
        r = M.newton(bg, np.array([x, y]), k * T / 8, 200, it=25)
        if r is None or not (bg.lo <= r["xmin"] and r["xmax"] <= bg.X) or abs(r["det"] - 1) > 1e-5:
            continue
        key = (round(float(r["turns"].real), 4), round(float(abs(r["turns"].imag)), 4))
        if key not in got:
            got.append(key)
            print("k %d x %s y %s turns %.6f %+.6fi trace %.3f %+.3fi path %.3f..%.3f (%.0f s)" % (k, np.round(r["x"], 5), np.round(r["y"], 5), r["turns"].real, r["turns"].imag, r["trace"].real, r["trace"].imag, r["xmin"], r["xmax"], time.time() - t), flush=True)
    if len(got) >= 3 or time.time() - t > float(argv[2]):
        break
print("done %.0f s, %d rings" % (time.time() - t, len(got)))
