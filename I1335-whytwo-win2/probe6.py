import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
bg = w.Bg(w.state_path(3.85, dirs)); om=bg.om
for kw in (dict(J=16), dict(J=12), dict(J=16, x0=5e-5), dict(J=16, ku=60, us=0.10), dict(J=16,h=2e-3)):
  for l in (1.1, 1.05):
    lam = {1.1: 0.6028783-1.5433088j, 1.05: 0.6443787-1.7654078j}[l]
    p = w.Why(bg, l, **kw); p.build(); f={}
    M = p.matching(lam, f); sv = np.linalg.svd(M, compute_uv=False)
    print(kw, l, ['%.1e'%(v/sv[0]) for v in sv[-4:]], 'gaps', f['c']['gap'], f['s']['gap'], '%.1e'%f['s']['tail'], flush=True)
