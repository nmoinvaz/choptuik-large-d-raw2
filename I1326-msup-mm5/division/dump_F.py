#!/usr/bin/env python3
"""The quad-double residual at a saved state, all four parts, on the build on PYTHONPATH:
dump_F.py SMDRIVER_DIR STATE.npz OUT.npz"""
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np  # noqa: E402
import smdriver as sd  # noqa: E402

z, meta = sd.load(sys.argv[2])
s = sd.solver_of(meta, threads=2)
s.set_segs(meta["segs"])
F = s.residual(z)
np.savez(sys.argv[3], F=np.asarray(F), nodes=np.asarray(meta["nodes"]), M=meta["M"])
print(np.asarray(F).shape, sd.fnorm(F))
