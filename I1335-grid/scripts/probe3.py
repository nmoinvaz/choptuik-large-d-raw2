import sys, numpy as np
sys.path.insert(0,'~/wgridmodes/solver')
from dss_colloc import load_state, solvers
zh,meta=load_state(sys.argv[1]); sm,sc=solvers(meta)
p1,c0,states,mS,aS,om=sm.unpack_ms(zh[None,:]); nodes=sm.nodes
P,M,A,C=sm.centre_series(p1,c0,om); Ps,Ms,As,Cs=sm.ssh_series(mS,aS,om)
def val(xi):
    if xi<nodes[0]: v=np.stack([sm.eval_series(S,xi) for S in (P,M,A,C)])
    elif xi>nodes[-1]: v=np.stack([sm.eval_series(S,1-xi) for S in (Ps,Ms,As,Cs)])
    else:
        k=max(i for i in range(len(nodes)) if nodes[i]<=xi)
        v=sm.seg(states[k],nodes[k],xi,om) if xi>nodes[k] else states[k]
    return v[:,0,:]
# compare two routes at x just either side of 0.7 and mid-node
for xi in (0.69,0.7,0.71):
    print(xi, val(xi)[0,[0,5,20]])
# smoothness: third difference of p/x on uniform grid in x
xs=np.linspace(0.05,1,191); y=np.array([val(x)[0,0]/x for x in xs])
d3=np.diff(y,3); print(np.array2string(np.abs(d3)[::6],precision=1))
for xi in (0.01,0.0199,0.02,0.0201):print(xi,val(xi)[0,0]/xi)
