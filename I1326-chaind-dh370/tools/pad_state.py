"""pad_state.py IN OUT J [M]: a conv_v state text file with zeros added in the powers up to J and, if given, the odd harmonics up to M (a start for continue at a larger block)."""
import sys
import numpy as np
t = open(sys.argv[1]).read().split()
M, J = int(t[0]), int(t[1]); K = (M + 1) // 2
x = np.array(t[4:], float).reshape(J + 1, 2, K, 2)
J2 = int(sys.argv[3]); M2 = int(sys.argv[4]) if len(sys.argv) > 4 else M; K2 = (M2 + 1) // 2
y = np.zeros((J2 + 1, 2, K2, 2)); y[:J + 1, :, :K, :] = x
open(sys.argv[2], "w").write(f"{M2}\n{J2}\n{t[2]}\n{t[3]}\n" + "\n".join(repr(float(v)) for v in y.ravel()) + "\n")
print(M, J, "->", M2, J2)
