import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S); As=g.pencil(S,absval=True); v0=g.translation_vector(S)
r=A[0]@v0+A[1]@v0+A[2]@v0; av=abs(v0); size=(As[0]@av+As[1]@av+As[2]@av).real
nA=len(S.mset['A'])*Nx
names=['rth','tth','tr','W']; 
for e,(r0,r1,ms_) in enumerate([(0,nA,S.mset['A']),(nA,2*nA,S.mset['A']),(2*nA,3*nA,S.mset['A']),(3*nA,S.N,S.mset['B'])]):
    rel=(abs(r[r0:r1])/np.maximum(size[r0:r1],1e-300)).reshape(len(ms_),Nx)   # [harmonic, node]
    print(names[e],'rel residual by harmonic (max over nodes):',' '.join('%d:%.0e'%(m,rel[i].max()) for i,m in enumerate(ms_) if m>=0))
    print('   by node (max over |m|<=8):',' '.join('%.0e'%rel[np.abs(ms_)<=8][:,j].max() for j in range(Nx)))
