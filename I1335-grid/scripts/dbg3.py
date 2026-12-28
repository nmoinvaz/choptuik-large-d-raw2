import sys; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
nd=g.Nodes(10); s=nd.s
for k in range(10): print(k, np.abs(nd.Th@s**k-k*s**k).max(), end=' | ')
print(); print(np.sort(np.linalg.eigvals(nd.Th).real)); print('e0 check',nd.e0@s**3, nd.e0@np.ones(10))
