import sys; path=sys.argv[1]; l=int(sys.argv[2]); Nx=int(sys.argv[3]); M=int(sys.argv[4]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,l,Nx,M,'even'); A=g.pencil(S)
cm=np.maximum(np.maximum(np.abs(A[0]).max(0),np.abs(A[1]).max(0)),np.abs(A[2]).max(0)); print('zero columns:',int((cm==0).sum()),' tiny (<1e-10 max):',int((cm<1e-10*cm.max()).sum()))
rm=np.maximum(np.maximum(np.abs(A[0]).max(1),np.abs(A[1]).max(1)),np.abs(A[2]).max(1)); print('zero rows:',int((rm==0).sum()), 'tiny:',int((rm<1e-10*rm.max()).sum()))
# where are tiny columns
nm=['H1','H2','K','chi']
for f in g.FIELDS:
    o0,o1=S.cols[f][:2]; c=cm[o0:o1].reshape(len(S.mset[f]),Nx); idx=np.argwhere(c<1e-8*cm.max()); print(f,'tiny cols (harm,node):',[(int(S.mset[f][a]),int(b)) for a,b in idx][:20])
nA=len(S.mset['A'])*Nx
for e,(r0,r1,ms_) in enumerate([(0,nA,S.mset['A']),(nA,2*nA,S.mset['A']),(2*nA,3*nA,S.mset['A']),(3*nA,S.N,S.mset['B'])]):
    c=rm[r0:r1].reshape(len(ms_),Nx); idx=np.argwhere(c<1e-8*rm.max()); print(['rth','tth','tr','W'][e],'tiny rows (harm,node):',[(int(ms_[a]),int(b)) for a,b in idx][:20])
# rank of A0 + random lam combination
rs=rm.copy(); rs[rs==0]=1; lam=0.37+0.2j
M1=(A[0]+lam*A[1]+lam**2*A[2])/rs[:,None]; sv=np.linalg.svd(M1,compute_uv=False); print('sv(lam) smallest',np.array2string(sv[-12:],precision=1))
