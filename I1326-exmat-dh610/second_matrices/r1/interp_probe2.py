import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt'); sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exmat/solver/proof')
import numpy as np, cone_matrix as cm
P=np.polynomial.polynomial
tg=cm.tangent_class()(sys.argv[1],sys.argv[2],0.22,100)
w=tg.T/280; t0=275*w
times=14
u=np.cos((2*np.arange(times)+1)*np.pi/(2*times))
X=np.array([tg.data(t0+w/2*(1+v)) for v in u])
V=np.polynomial.chebyshev.chebvander(u,times-1); co=np.linalg.solve(V,X)
for ux in (-0.93,-0.31,0.12,0.77):
    x=tg.data(t0+w/2*(1+ux)); print('data err',np.abs(x-np.polynomial.chebyshev.chebval(ux,co)).max(), np.abs(x).max())
x=tg.data(t0+w/2*(1+0.12)); D=tg.DN(x); D2=tg.DN(x*(1+1e-9)); print('DN sens', np.abs(D2-D).sum(0).max())
# repeat evaluation noise
print('DN repeat', np.abs(tg.DN(x)-D).max())
