"""Where a ring log's phase steps are largest, and the steps over 0.8. usage: steps.py LOG"""
import re, sys
import numpy as np

text = open(sys.argv[1]).read()
a = np.array([[float(v) for v in m] for m in re.findall(r"^  at (\S+) (\S+)i ln\|det\| (\S+) arg (\S+)$", text, re.M)])
z, ln, arg = a[:, 0] + 1j * a[:, 1], a[:, 2], a[:, 3]
mid = (z.real.max() + z.real.min()) / 2
low = z.imag > 0
z, ln, arg = (np.concatenate([v, w[low][::-1]]) for v, w in ((z, z.conj()), (ln, ln), (arg, -arg)))
u = ((z - mid) / abs(z - mid).max())[:, None] ** np.arange(7)
p = np.linalg.lstsq(u.real, ln, rcond=None)[0]
g = arg - (u @ p).imag
step = np.angle(np.exp(1j * (np.roll(g, -1) - g)))
resid = ln - (u.real @ p)
for k in np.argsort(-abs(step))[:60]:
    print(f"step {step[k]:+.2f} between {z[k]:.4f} and {z[(k + 1) % len(z)]:.4f}")
print(f"ln|det| residual after the trend: {resid.min():.2f} to {resid.max():.2f}")
