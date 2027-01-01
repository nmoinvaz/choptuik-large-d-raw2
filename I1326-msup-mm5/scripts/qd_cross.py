#!/usr/bin/env python3
"""Each build's quad-double residual at each build's quad-double state: qd_cross.py SMDRIVER_DIR OLD.npz NEW.npz
The kernel is the one on PYTHONPATH."""
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np  # noqa: E402
import smdriver as sd  # noqa: E402

for name, path in zip(("old", "new"), sys.argv[2:4]):
    z, meta = sd.load(path)
    s = sd.solver_of(meta, threads=2)
    s.set_segs(meta["segs"])
    F = s.residual(z)
    parts = np.asarray(F)
    print(f"at the {name} state: max |F| {sd.fnorm(F):.6e}, steps {sum(len(g) - 1 for g in meta['segs'])}")
