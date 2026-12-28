import sys; path=sys.argv[1]; Nx=int(sys.argv[2]); M=int(sys.argv[3]); sys.argv=['x']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g, scipy.linalg as sl
B,S=g.case(path,1,Nx,M,'even'); A=g.pencil(S)
rs=np.maximum(np.abs(A[0]).max(1),np.abs(A[1]).max(1))
def sing(lam):
    M1=(A[0]+lam*A[1]+lam**2*A[2])/rs[:,None]; u,sv,vh=np.linalg.svd(M1); return sv,vh
sv1,vh1=sing(0.3); sv2,vh2=sing(-1.7+0.5j)
print('sv lam=0.3',np.array2string(sv1[-6:],precision=1)); print('sv lam=-1.7+.5i',np.array2string(sv2[-6:],precision=1))
P1=vh1[-3:].conj(); P2=vh2[-3:].conj()
print('principal cosines between 3-dim smallest right spaces:',np.round(sl.svdvals(P1@P2.conj().T),4))
# describe the null vectors: per field, per harmonic, Chebyshev content
for q in range(3):
    v=vh1[-1-q].conj(); 
    print('null',q,'|v| by field:',[round(float(np.linalg.norm(v[S.cols[f][0]:S.cols[f][1]])),3) for f in g.FIELDS])
    for f in g.FIELDS:
        o0,o1=S.cols[f][:2]; vv=v[o0:o1].reshape(len(S.mset[f]),Nx); mi=np.argmax(np.linalg.norm(vv,axis=1)); 
        print('   ',f,'main harmonic',S.mset[f][mi],' nodal values',np.array2string(np.abs(vv[mi]),precision=2)[:90])
