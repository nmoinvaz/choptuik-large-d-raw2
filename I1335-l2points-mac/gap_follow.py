"""gap_follow.py L D-STATE OUT.csv Nx:M,Nx:M..  the slowest physical shapes (Re > -1.6) of solution 1 near given shifts, by shift-invert only, both classes; one CSV row each"""
import csv, os, sys, time
l, path, out, sizes = int(sys.argv[1]), sys.argv[2], sys.argv[3], [tuple(map(int, s.split(":"))) for s in sys.argv[4].split(",")]
beta = sys.argv[5] if len(sys.argv) > 5 else "0.2"
sys.argv = [sys.argv[0], "modes", str(l), path, f"--beta={beta}"]
sys.path.insert(0, os.getcwd())
import numpy as np
import mode_scalar_grid as g
g.DENSE_MAX = 0
new = not os.path.exists(out); h = open(out, "a", newline=""); w = csv.writer(h, lineterminator="\n")
if new: w.writerow("D,omega,l,class,Nx,M,beta,re,im,constraint,physical,seconds".split(","))
for Nx, M in sizes:
    for par in ("even", "odd"):
        t = time.time(); B, S = g.case(path, l, Nx, M, par); om = B.bg_w
        sh = [0.15, -0.35 + 0.25j * om, -0.35 + 0.5j * om, -0.35 + 0.75j * om, -0.9] if l == 2 else [1.05]
        for lam, c, v, ok in g.candidates(S, shifts=sh, nev=8):
            if lam.real < -1.6 or lam.imag < -1e-6: continue
            w.writerow([f"{B.D:.6g}", f"{om:.8f}", l, par, Nx, M, beta, f"{lam.real:.7f}", f"{lam.imag:.7f}", f"{max(c.values()):.1e}", int(ok), f"{time.time() - t:.0f}"])
        h.flush(); print(f"D {B.D:.3f} l {l} {par} Nx {Nx} M {M} N {S.N} {time.time() - t:.0f} s", flush=True)
