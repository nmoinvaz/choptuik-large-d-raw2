import sys; path=sys.argv[1]; l=int(sys.argv[2]); Nx=int(sys.argv[3]); M=int(sys.argv[4]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
B,S=g.case(path,l,Nx,M,'even'); A=g.pencil(S)
rs=np.maximum(np.maximum(np.abs(A[0]).max(1),np.abs(A[1]).max(1)),np.abs(A[2]).max(1))
St=np.vstack([A[0]/rs[:,None],A[1]/rs[:,None],A[2]/rs[:,None]])
u,sv,vh=np.linalg.svd(St,full_matrices=False); print('stacked sv smallest',np.array2string(sv[-8:],precision=1),'largest',sv[0])
for q in range(1,4):
    v=vh[-q].conj(); print('vec',q,'weight by field',[round(float(np.linalg.norm(v[S.cols[f][0]:S.cols[f][1]])),3) for f in g.FIELDS])
    for f in g.FIELDS:
        o0,o1=S.cols[f][:2]; vv=v[o0:o1].reshape(len(S.mset[f]),Nx); wm=np.linalg.norm(vv,axis=1); 
        print('   ',f,'weight by |m|:',{int(abs(m)):round(float(wm[abs(S.mset[f])==abs(m)].sum()),2) for m in S.mset[f] if m>=0}, ' by node (norm):',np.array2string(np.linalg.norm(vv,axis=0),precision=2)[:80])
