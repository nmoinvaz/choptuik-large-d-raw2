import math, sys, numpy as np
from scipy.special import ellipk
sys.path.insert(0, 'D:/choptuik-moderule/solver/inner_conv')
import limit_center as LC
for th0 in (0.05, 0.2, 0.5):
    B, a0, y0, phi = LC.pendulum(th0, 256)
    f = np.fft.fft(y0) / 256
    m = e = math.exp(-2 * th0)
    for par in (m, 1 - m):
        q = math.exp(-math.pi * ellipk(1 - par) / ellipk(par))
        print(th0, 'par', round(par, 4), 'q', q, 'a_m (1+q^m)/q^(m/2):', [round(float(f[n].real) * (1 + q ** n) / q ** (n / 2), 6) for n in (1, 3, 5, 7, 9)], '(1-q^m):', [round(float(f[n].real) * (1 - q ** n) / q ** (n / 2), 6) for n in (1, 3, 5, 7)])
