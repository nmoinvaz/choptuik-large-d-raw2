import sys, time, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
rows = [tuple(r) for r in w.table("why_two_lobes.csv")]
D = float(sys.argv[1])
bg = w.Bg(w.state_path(D, dirs))
for l in (float(v) for v in sys.argv[2].split(",")):
    hit = [r for r in rows if float(r[0]) == D and abs(float(r[1]) - l) < 1e-9]
    if not hit: print(D, l, 'no track point'); continue
    g = complex(float(hit[0][2]), float(hit[0][3]))
    for J, cfl in ((16, 1.0), (20, 1.0), (24, 1.0), (16, 0.5)):
        t = time.time()
        p = w.Why(bg, l, J=J, ku=36 if J < 24 else 44); p.stepped = True; p.cfl = cfl
        p.step = lambda x, p=p: p.cfl * p.bg.gap(x) / (p.om * (2 * p.J + 1))
        p.build()
        lam, ok, fixed = p.solve(g, tol=1e-7)
        print(D, l, J, cfl, f'{lam.real:+.6f}{lam.imag:+.6f}i', ok, f'{time.time()-t:.0f}s', flush=True)
        g = lam
