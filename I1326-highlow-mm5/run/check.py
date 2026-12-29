#!/usr/bin/env python3
"""check.py OUT SOL STATE.txt M J: the state of low_dx.py re-solved from itself at another M or J, in OUT.  Exits 1, and writes a STOP file beside STATE,
if Delta moves by 1e-6 or more, or if there is no solve.  --mutate=shift adds 2e-6 to the first Delta and must exit 1."""
import os, re, sys
import numpy as np
import low_dx as W

a = [v for v in sys.argv[1:] if not v.startswith("--")]; out, sol, path, M, J = a; os.makedirs(out, exist_ok=True)
s = W.load(path); D = re.search(r"_D([0-9.]+)_M", path)[1]; d0 = 2 * np.pi / s["w"] + (2e-6 if "--mutate=shift" in sys.argv else 0)
r = W.solve(out, sol, W.x_of(D), W.shape(s, int(M), int(J), s["a"]))
move = None if r is None else abs(2 * np.pi / r["w"] - d0); ok = move is not None and move < 1e-6
print(f"{'ok  ' if ok else 'FAIL'} solution {sol} D {D}: M {s['M']} J {s['J']} against M {M} J {J}: Delta moves by {move if move is None else format(move, '.1e')}", flush=True)
if not ok and "--mutate=shift" not in sys.argv: open(os.path.join(os.path.dirname(path), "STOP"), "w").write(path + "\n")
sys.exit(not ok)
