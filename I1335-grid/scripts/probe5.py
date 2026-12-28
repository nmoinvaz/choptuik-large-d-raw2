import sys, numpy as np
sys.path.insert(0,'~/wgridmodes/solver'); sys.path.insert(0,'~/wgridmodes/solver/inner_conv'); sys.argv=['x']
import mode_scalar_grid as g
from numpy.polynomial import chebyshev as Ch
path='~/ingrid/d4hm_D4.0000_M96.npz'
class FakeNodes:
    def __init__(s,svals): s.s=np.array(svals); s.x=np.sqrt(s.s); s.N=len(s.s)
for beta in (None,0.5,0.2,0.1,0.05):
    N=30; j=np.arange(N); zeta=(1+np.cos(2*np.pi*j/(2*N-1)))/2     # in (0,1]
    if beta is None: s=zeta
    else:
        z1=1/(1+beta); z=zeta*z1; s=beta*z/(1-z)
    nd=FakeNodes(s); B=g.BgG.__new__(g.BgG); B.nd=nd; B.flat=False; B.w=1.0; B.n=2.0
    # reuse load() for sampling only
    B.load(path)
    out=[]
    for nm,y in (('a',B.a[:,0]),('c',B.c[:,0]),('(p-m)/x',(B.p-B.m)[:,0]/nd.x),('(p+m)/x2',(B.p+B.m)[:,0]/nd.x**2)):
        V=Ch.chebvander(2*zeta-1,N-1); co=np.linalg.solve(V,y); out.append((nm,np.abs(co)[-4:].max()/np.abs(co).max()))
    print('beta',beta,' '.join('%s:%.0e'%o for o in out),flush=True)
