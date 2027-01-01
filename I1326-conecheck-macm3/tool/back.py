"""back.py CODE STATE FOLDER POINTS

log_inputs.py `back` at 1e-7 off, with the factors in files of FOLDER as `log_chain.py solve --dir` keeps them (without
that they are held in memory, which these rows do not fit).  The result goes into POINTS.  Exit 1 when `back` fails."""

import sys

code, state, folder, points = sys.argv[1:]
sys.path.insert(0, f"{code}/solver/inner_conv")
import log_chain
import log_inputs

log_chain.Pieces.folder = folder
sys.exit(not log_inputs.back(state, 1e-7, 1e-29, False, points))
