#!/usr/bin/env python3
"""Saves the smallest right singular vectors of R J at the series seed (uend 1.3): probe.py's inverse iteration, unchanged.

usage: vec.py STATE D M N OUT.npz
"""
import importlib.util
import json
import os
import sys

import numpy as np

spec = importlib.util.spec_from_file_location("probe", os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe.py"))
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)
lc = probe.lc

path, D, M, N, out = sys.argv[1:6]
u0 = f"{lc.CENTER / lc.near_scale(D, M, probe.UEND, path):.3g}"
s = lc.Log(D, int(M), int(N), probe.UEND, u0, "n1")
x = lc.start(s, path)
s.join(x)
f, J, d, _ = probe.step(s, x)
keep = {}
result = probe.smallest(s, f, J, d, 0, keep=keep)
print(json.dumps({k: result[k] for k in ("smallest", "check_miss", "check")}), flush=True)
np.savez(out, D=D, M=int(M), N=int(N), u0=u0, x=x.h, d=d.h, **keep)
sys.exit(0 if result["check"] else 1)
