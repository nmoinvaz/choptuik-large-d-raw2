import sys, numpy as np, time
sys.path.insert(0,'~/wgridmodes/solver')
from dss_colloc import load_state, solvers
f=sys.argv[1]; Nx=int(sys.argv[2])
zh,meta=load_state(f); sm,sc=solvers(meta)
H,K,L=sm.layout()
p1,c0,states,mS,aS,om=sm.unpack_ms(zh[None,:])
nodes=sm.nodes
# Chebyshev-Radau in s: s_i in (0,1], 
def radau(N):
    # points s = (1+cos(2 pi k/(2N-1)))/2? Gauss-Radau (Legendre) not Chebyshev; use Chebyshev "second-kind-like": x_j=cos(2pi j/(2N-1)), j=0..N-1 includes +1 not -1
    j=np.arange(N); return (1+np.cos(2*np.pi*j/(2*N-1)))/2
s=radau(Nx); x=np.sqrt(s)
t=time.time()
P,M,A,C=sm.centre_series(p1,c0,om); Ps,Ms,As,Cs=sm.ssh_series(mS,aS,om)
vals=[]
for xi in x:
    if xi<nodes[0]:
        v=np.stack([sm.eval_series(S,xi) for S in (P,M,A,C)])
    elif xi>nodes[-1]:
        v=np.stack([sm.eval_series(S,1-xi) for S in (Ps,Ms,As,Cs)])
    else:
        k=max(i for i in range(len(nodes)) if nodes[i]<=xi)
        v=sm.seg(states[k],nodes[k],xi,om) if xi>nodes[k] else states[k]
    vals.append(v[:,0,:])
vals=np.array(vals) # Nx,4,N
print('time',time.time()-t, vals.shape)
np.save('/tmp/vals.npy',vals)
# check continuity: Chebyshev coefficients of a (tau fixed index 0) in s
from numpy.polynomial import chebyshev as Ch
for q,nm in enumerate('pmac'):
    y=vals[:,q,0].copy()
    if nm in 'pm': y=y/x
    # fit Chebyshev in 2s-1 with Nx points (interpolation through radau pts)
    V=Ch.chebvander(2*s-1,Nx-1); co=np.linalg.solve(V,y)
    print(nm, 'cheb coef tail', np.abs(co[-6:]), 'max',np.abs(co).max())
y=vals[:,0,0]/x; V=Ch.chebvander(2*s-1,Nx-1); co=np.linalg.solve(V,y); print(np.array2string(np.abs(co),precision=1))
print('x',np.round(x,3))
print(np.array2string(y,precision=6))
print('--- parity-corrected')
for nm,y in (('(p+m)/x^2',(vals[:,0,0]+vals[:,1,0])/x**2),('(p-m)/x',(vals[:,0,0]-vals[:,1,0])/x)):
    co=np.linalg.solve(V,y); print(nm,np.array2string(np.abs(co)[::3],precision=1))
