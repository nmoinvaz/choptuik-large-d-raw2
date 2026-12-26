# solution 2 at D = 20.043653 with M = 21 harmonics (J = 160), from the M = 25 state truncated
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/inner_conv")
from conv_v import ConvV, newton
o = np.load("states/s2_D20.043653.npz")
a, e, J = o["a"].item(), float(o["e"]), o["J"].item()
big, q = ConvV(o["M"].item(), J, a, e), ConvV(21, J, a, e)
y, r, step = newton(q, q.lift(big, o["x"]), show=True)
res = float(np.abs(q.res(y)).max())
np.savez("states/s2_D20.043653_M21.npz", M=21, J=J, a=a, e=e, x=y)
print("Delta M25", big.report(o["x"])["Delta"], "M21", q.report(y)["Delta"], "residual", res, "step", float(step), "passed", bool(res < 1e-9 and step < 1e-9))
