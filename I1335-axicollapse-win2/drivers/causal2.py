"causal stencils and degree l held at zero at the nodes i < i0"
import numpy as np, lin, filt
from causal import Causal
CASES = (('psi', 2, 1), ('psi', 4, 3), ('psi', 4, 4), ('psi', 6, 6), ('psi', 8, 8), ('psi', 8, 10),
         ('f', 2, 1), ('f', 2, 2), ('f', 4, 3), ('f', 4, 4), ('f', 4, 6), ('f', 6, 6), ('f', 6, 7), ('f', 8, 8), ('f', 8, 11))
for st in (2, 3, 4, 6):
    sc = Causal(st=st); sc.ahead = 1
    out = []
    for field, l, i0 in CASES:
        g, node = filt.growth(sc, l, field, i0)
        out.append(f'{field}{l}/{i0} {g:.3g}@{node}')
    print(f'st={st}', ' | '.join(out), flush=True)
