import sys, numpy as np, time
sys.path.insert(0,'~/wgridmodes/solver')
from dss_colloc import load_state, solvers
f=sys.argv[1]
zh,meta=load_state(f); sm,sc=solvers(meta)
H,K,L=sm.layout()
p1,c0,states,mS,aS,om=sm.unpack_ms(zh[None,:])
print(meta['D'],meta['M'],'N',sm.N,'omega',om, 'nodes',meta['nodes'])
t=time.time(); F=sm.residual(zh[None,:])[0]; print('resid',np.abs(F).max(), time.time()-t)
print('Delta', 2*np.pi/om[0], zh[-1])
