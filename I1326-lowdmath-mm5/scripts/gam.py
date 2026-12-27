"""the solve of a state again with the map's gam times 1.01: prints the program's arguments"""
import sys, numpy as np
q = np.load(sys.argv[1]); print(sys.argv[1], q["D"], ":".join(str(q[k]) for k in ("M", "degrees", "uend", "u0", "bend", "cut")))
