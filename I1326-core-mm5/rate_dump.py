"""F over one half echo of each state, to rates.npz. Arguments: the code checkout, the folder with the states."""
import os
import sys

import numpy as np

code, states = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(code, "solver/newmath"))
sys.argv = sys.argv[:1]
import reversal_core as R

out = {}
for key in R.STATES:
    S = R.State(states, key)
    L = np.linspace(0, S.h, 4001)
    out[f"{key[0]}_{key[1]}"] = np.array([L, S.up * S.rate(S.flip - L)])
    out[f"h_{key[0]}_{key[1]}"] = S.h
np.savez("rates.npz", **out)
