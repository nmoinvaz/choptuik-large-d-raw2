import sys, numpy as np
sys.path.insert(0,'~/wgridmodes/solver')
from dss_colloc import load_state, solvers
zh,meta=load_state(sys.argv[1]); sm,sc=solvers(meta)
p1,c0,states,mS,aS,om=sm.unpack_ms(zh[None,:]); nodes=sm.nodes
print(meta['D'],'Delta',2*np.pi/om[0], 'nodes',nodes)
for k in (0,len(nodes)//2,len(nodes)-1):
    st=states[k][:,0,:]
    for q,nm in enumerate('pmac'):
        f=np.abs(np.fft.rfft(st[q]))/st.shape[1]
        print(nodes[k],nm,'harm 0,2,4..: ',' '.join('%.0e'%f[i] for i in (0,1,2,3,5,9,15,21,31,45,63,80,95)))
