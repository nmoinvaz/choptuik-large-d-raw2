#!/usr/bin/env python3
"""newd.py OUTDIR M THREADS D[,D...] STATE STATE ...: solution 1 at dimensions with no stored state: Lagrange interpolation in D of stored states with one layout, re-sampled to M, then Newton (hpkernel.driver.deflated_newton) to 1e-15."""
import os, sys
import numpy as np
from hpkernel.driver import deflated_newton, load, make_solver, resample_z, save
out, M, th = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); Ds = [float(v) for v in sys.argv[4].split(",")]; S = [load(f) for f in sys.argv[5:]]; m0 = S[0][2]; nodes = list(m0["nodes"])
assert all(list(m["nodes"]) == nodes and m["M"] == m0["M"] for _, _, m in S), "the states have different layouts"
Dk = np.array([m["D"] for _, _, m in S]); bad = 0
for D in Ds:
    near = np.argsort(abs(Dk - D))[:6]; w = [np.prod([(D - Dk[j]) / (Dk[i] - Dk[j]) for j in near if j != i]) for i in near]; z = sum(c * (S[i][0] + S[i][1]) for c, i in zip(w, near)); zl = np.zeros_like(z)
    if M != m0["M"]: z, zl = resample_z(z, m0["M"], M, len(nodes))
    s = make_solver(D, M, nodes=nodes, kt=36, kc=60, ks=127, threads=th, kfreeze=None); s.set_segs(s.plan(z, zl, 1e-24, 0.05)); F0 = float(np.abs(np.asarray(s.residual(z, zl)[0])).max()); print(f"D {D} start |F| {F0:.1e}", flush=True)
    z, zl, h = deflated_newton(s, z, zl, tol=1e-15, it_max=6, w=24, verbose=False); F = h[-1]["F"]; h1 = np.abs(z[2 * M:2 * M + 4 * M]).max(); bad += F > 1e-13
    save(os.path.join(out, f"new_D{D:.4f}.npz"), z, zl, dict(D=D, M=M, nodes=nodes, kt=36, kc=60, ks=127, F=F, kfreeze=None)); print(f"D {D} M {M} start |F| {F0:.1e} end {F:.1e} period {z[-1] + zl[-1]:.12f}", flush=True)
sys.exit(1 if bad else 0)
