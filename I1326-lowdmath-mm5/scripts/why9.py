import sys; sys.path[:0]=["/Users/nathan/Source/out-1326math/tool17"]
import numpy as np, log_chain as ch, log_colloc as lc, log_inputs as li
ch.WEAK=float(sys.argv[2])
s,q,x=li.system(sys.argv[1]); F,f,Jq=li.factor(s,q,x); J=F.exact; nf=q.nf; z=li.smooth(s,np.random.default_rng(7)); b=(Jq@z[:,None])[:,0]; y=F.once(b); y=y+F.once(b-(Jq@y[:,None])[:,0]); e=z-y; r=(Jq@e[:,None])[:,0]
print("error",f"{e.max():.1e}","J times it",f"{r.max():.1e}"); d=F.once(r); print("once gives it back within",f"{(d-e).max()/e.max():.1e}")
X=ch.Cols(F.mem,"x"); n0=len(q.loc); G=ch.Whole(J,r[:nf,None]); Y=lc.QD(np.zeros((2,2*q.K,q.N+1,1)))
for n in range(n0): Y[:,:,J.new(n)]=X.get(n)
t=(Jq@ch.stack(Y.reshape(nf,1),lc.QD(np.zeros((q.L+1,1))))); top=t[:nf].reshape(2,2*q.K,q.N+1,1)
for n in range(n0):
    R=J.flat(n,top[:,:,J.new(n)])-J.flat(n,G.get(n))
    if F.sh[n]: u,v=F.sh[n]; R=R+lc.quad(u)@(lc.quad(v)@J.flat(n,Y[:,:,J.new(n)]))
    print("piece",n,"size of x",f"{X.get(n).max():.1e}","A x - f",f"{R.max():.1e}")
vte=ch.stack(*[lc.quad(F.sh[n][1])@J.flat(n,e[:nf].reshape(2,2*q.K,q.N+1,1)[:,:,J.new(n)]) for n in F.V]); vtx=F.dot(X,1); print("V^T e",f"{vte.max():.1e}","V^T x",f"{vtx.max():.1e}")
w=ch.stack(vte,e[nf:,None]); C=ch.cat(1,F.C@lc.DD(F.Z[0]),ch.stack(lc.quad(F.Z[1][:F.r])-F.dot(F.Xk,F.Z[1].shape[1]),J.low(F.Xk,F.Z[1].shape[1])+J.end@F.Z[1][F.r:])); Z=np.hstack(F.Z); wz=lc.quad(np.linalg.solve(Z,w.h)); 
for _ in range(6): wz=wz+lc.quad(np.linalg.solve(Z,(w-lc.quad(Z)@wz).h))
B=ch.stack(vtx,r[nf:,None]-J.low(X,1)); print("small system: C w - b with the true w",f"{(C@(wz*lc.quad(1.0))-B).max():.1e}","b",f"{B.max():.1e}", "w", f"{w.max():.1e}")
yy=lc.QD(*F.small.solve(*((B*F.scale[:,None]).p))); print("small solve: C y - b",f"{(C@yy-B).max():.1e}", "y against the true one", f"{(yy-wz).max()/wz.max():.1e}")
for n in range(n0):
    v=J.flat(n,e[:nf].reshape(2,2*q.K,q.N+1,1)[:,:,J.new(n)]); a=J.flat(n,Y[:,:,J.new(n)]); m=F.Z[0].shape[1]; h=F.Xk.get(n); h=h.reshape(-1,h.shape[3])@wz[m:]; g=lc.quad(F.X.get(n).reshape(h.shape[0],-1))@(lc.quad(F.Z[0]*F.sign)@wz[:m]); h2=F.Xk.get(n).reshape(h.shape[0],-1)
    print("piece",n,"x + X w - e with the true w",f"{(X.get(n).reshape(-1,1)+h+g-e[:nf].reshape(2,2*q.K,q.N+1,1)[:,:,J.new(n)].reshape(-1,1)).max():.1e}", "strong part", f"{g.max():.1e}")
