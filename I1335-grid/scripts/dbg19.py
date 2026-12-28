import sys; path=sys.argv[1]; sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B=g.BackDss(path,J=30)
ga=np.abs(B.a.a)/g.ms.Ctx.Lam**np.arange(31)[:,None]
print('radius',B.radius,'Lam',g.ms.Ctx.Lam); print('max |a_j| (unscaled) j=0,5,10,20,30:',[float('%.2e'%ga[j].max()) for j in (0,5,10,20,30)])
