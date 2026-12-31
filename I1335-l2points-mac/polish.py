#!/usr/bin/env python3
"""polish.py IN.npz OUT.npz [TOL [THREADS [W [LS]]]]: Newton in four parts (hpkernel.driver.newton_qd) from a state already on the wanted nodes; saved with z2, z3."""
import sys, time
import numpy as np
from hpkernel.driver import load_q, make_solver, newton_qd, save_q
z, m = load_q(sys.argv[1]); tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-30; th = int(sys.argv[4]) if len(sys.argv) > 4 else 2; w = int(sys.argv[5]) if len(sys.argv) > 5 else 24; ls = sys.argv[6] if len(sys.argv) > 6 else "dz"; t = time.time(); D0 = float(z[0][-1])
s = make_solver(m["D"], m["M"], nodes=list(m["nodes"]), kt=36, kc=146, ks=130, threads=th, kfreeze=None); s.set_segs(s.plan(z[0], z[1], 1e-40, 0.05))
z, hist, conv = newton_qd(s, z, tol=tol, it_max=10, verbose=True, w=w, ls=ls); F = hist[-1].get("F_new", hist[-1]["F"])
save_q(sys.argv[2], z, dict(m, kc=146, ks=130, F=F, solver="qd")); print(f"D {m['D']} |F| {F:.2e} conv {conv} period {float(z[0][-1])!r} change {float(z[0][-1]) - D0:+.1e} {time.time() - t:.0f} s"); sys.exit(0 if F < 1e-26 else 1)
