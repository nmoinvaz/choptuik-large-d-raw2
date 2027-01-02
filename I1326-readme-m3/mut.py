from exp import *
import exp
from copy import deepcopy
S, P = deepcopy(exp.series), dict(exp.period)
for k in (1, 4, 6):
    for mut in ('scale1.001', 'scale1.0001', 'sign', 'period1.00001'):
        exp.series.update(deepcopy(S)); exp.period.update(P)
        c = exp.series[k, 'center']
        if mut.startswith('scale'): f = float(mut[5:]); exp.series[k, 'center'] = [(n, a * f, b * f) for n, a, b in c]
        if mut == 'sign': n, a, b = c[1]; c[1] = (n, a, -b)
        if mut.startswith('period'): exp.period[k] *= float(mut[6:])
        r = march(k, 128 if k < 5 else 192, (0.998, 0.999))
        print(k, mut, None if r is None else ('radius %.1e field %.1e' % r[:2]), flush=True)
