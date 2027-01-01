import numpy as np, math
from dss import *
for key in ((7,11.75),(7,9.3),(6,8.25)):
    d=Dss(key); print(key,'mu',d.mu,'worst',d.worst,'nseg',len(d.X),flush=True)
    f=d.rs.fourier
    for x,y in zip(d.X[0][1:4],d.Y[0][:3]):
        t=np.array([(0+math.log1p(x)/d.mu)%(4*np.pi)])
        print('  x',x,[round(float(f(y[a],t,a>4)[0]),4) for a in (0,1,2,5,6)],flush=True)
