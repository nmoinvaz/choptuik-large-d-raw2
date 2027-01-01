#!/usr/bin/env python3
"""predict_ln.py OUT.rts D STATE.rts...: the state at D by Lagrange's polynomial in ln(D - 2) through the given states.
The fields are scaled by sqrt(D_state / D) as rtshoot predict does for its 1/D variable; mu (the last entry) is not."""
import math
import sys

import numpy as np

sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt")
from rt_shoot import read, write  # noqa: E402

out, D, files = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
states = [read(f) for f in files]
assert len({(h["M"], tuple(h["nodes"])) for h, _ in states}) == 1 and len(states) >= 6, "six states of one layout"
var = lambda d: math.log(d - 2)
acc = np.zeros_like(states[0][1][0])
for i, (hi, pi) in enumerate(states):
    w = 1.0
    for j, (hj, _) in enumerate(states):
        if j != i:
            w *= (var(D) - var(hj["D"])) / (var(hi["D"]) - var(hj["D"]))
    scale = np.full(len(acc), math.sqrt(hi["D"] / D))
    scale[-1] = 1.0
    acc += w * scale * pi[0]
h = states[0][0]
write(out, D, h["M"], h["nodes"], [acc])
print(f"{out}: D {D} from {len(states)} states, D {[s[0]['D'] for s in states]}")
