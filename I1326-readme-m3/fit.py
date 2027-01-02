"""how well flow_period.start's degree-10 polynomial in ln X on [-0.4, 0] holds each start's H, per piece (largest over the pieces)"""
import sys, numpy as np
sys.argv.append('--x')
sys.path.insert(0, '/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath')
import march_start as ms
import flow_period as fp
y = -.2 - .2 * np.cos(np.pi * np.arange(60) / 59)
for k, S in ((1, 20), (2, 20), (3, 20), (4, 20), (5, 20), (6, 20)):
    d = ms.Data(k); worst = 0; tail = 0; big = 0
    for j in range(S):
        f = d(j * d.h / S)
        v = f(np.exp(y)); c = fp.CHEB.chebfit(y / .2 + 1, v, 10)
        worst = max(worst, np.abs(fp.CHEB.chebval(y / .2 + 1, c) - v).max()); tail = max(tail, np.abs(c[-3:]).max()); big = max(big, np.abs(f(np.linspace(0, 1, 2000))).max())
    print(k, 'fit miss %.1e, last three coefficients %.1e, largest |H| %.2f, piece length %.3f' % (worst, tail, big, d.h / S))
