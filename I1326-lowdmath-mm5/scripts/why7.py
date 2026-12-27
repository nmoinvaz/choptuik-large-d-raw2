import sys; sys.path[:0]=["/Users/nathan/Source/out-1326math/tool17"]
import numpy as np, log_chain as ch, log_colloc as lc, log_inputs as li
s,q,x=li.system(sys.argv[1]); F,f,Jq=li.factor(s,q,x); J=F.exact; k=F.Z[1].shape[1]; W=F.sign*F.Z[1]; cols=[0,k//2,k-1]; nf=q.nf; m=len(cols)
A=lc.QD(np.zeros((2,2*q.K,q.N+1,m)))
for n in range(len(q.loc)): A[:,:,J.new(n)]=F.Xk.get(n)[:,:,:,cols]
X=A.reshape(nf,m); full=ch.stack(X,lc.QD(np.zeros((q.L+1,m)))); r=Jq@full; top=r[:nf].reshape(2,2*q.K,q.N+1,m); nr=F.r; first=dict(zip(F.V,np.cumsum([0]+[len(F.sh[n][1]) for n in F.V])))
print("size of X",X.max())
for n in range(len(q.loc)):
    R=J.flat(n,top[:,:,J.new(n)]); B=J.flat(n,J.at(J.cols,J.new(n)))@W[nr:,cols]
    if F.sh[n]: u,v=F.sh[n]; R=R+lc.quad(u)@(lc.quad(v)@J.flat(n,A[:,:,J.new(n)])); B=B+lc.quad(u)@W[first[n]:first[n]+u.shape[1],cols]
    print("piece",n,"A X - B:",[f"{v:.1e}" for v in np.abs((R-B).h).max(0)],"B",f"{B.max():.0e}")
low=J.low(F.Xk,k); print("low rows against the whole tangent:",np.abs((low[:,cols]-r[nf:]).h).max(), "size",low.max())
C=ch.cat(1,F.C@lc.DD(F.Z[0]),ch.stack(lc.quad(F.Z[1][:nr])-F.dot(F.Xk,k),low+J.end@F.Z[1][nr:])); g=np.random.default_rng(3); y0=lc.quad(g.normal(size=(len(C.h),1))); b=C@y0; y=lc.QD(*F.small.solve(*((b*F.scale[:,None]).p))); print("small system: a known y comes back within",(y-y0).max(), "singular values", np.linalg.svd(C.h/np.abs(C.h).max(1)[:,None])[1][[0,-3,-2,-1]])
