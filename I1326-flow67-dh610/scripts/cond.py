import sys; ARGS=sys.argv[1:]
# singular values of the closing matrix A (phase row included) at the stored state: K D PIECES N RTOL
from st2 import *
import dsf
k,D,S,N=int(ARGS[0]),float(ARGS[1]),int(ARGS[2]),int(ARGS[3]); rt=float(ARGS[4]); dsf.KN=20
F=FromState((k,D)); P=Problem(D-2,F,F.d.h,S,N=N,rtol=rt); s=P
E=s.ends(); r=s.residual(E); off=np.cumsum([0]+[f.M for f in s.f]); T=off[-1]; A=np.zeros((T+1,T+1))
for j in range(s.S):
    f=s.f[j]; kk=(j+1)%s.S; Z=f.evolve(s.H[j],0,steps=E[j][1],tangent=True); I=imat(f,s.f[kk]); A[off[kk]:off[kk+1],off[j]:off[j+1]]+=I@Z[:,1:]; A[off[kk]:off[kk+1],off[kk]:off[kk+1]]-=(1 if kk else -1)*np.eye(s.f[kk].M); A[off[kk]:off[kk+1],T]=I@f.rhs(Z[:,0])/s.S
f0=s.f[0].rhs(s.H[0]); wt=np.gradient(np.log(s.f[0].X+.02)); A[T,:off[1]]=f0*wt
print('T',T,'residual %.1e'%max(abs(v).max() for v in r),flush=True)
U,sv,Vt=np.linalg.svd(A); print('sv max %.3e'%sv[0],'smallest 8:',' '.join('%.2e'%v for v in sv[-8:]),flush=True)
for i in (1,2,3):
    v=Vt[-i]; print('  vec %d: sigma %.2e  h-component %.3f  largest H component %.3f at piece %d'%(i,sv[-i],v[T],abs(v[:T]).max(),np.argmax([abs(v[off[j]:off[j+1]]).max() for j in range(S)])))
kh=np.sqrt(((Vt[:,T]/sv)**2).sum()); print('h amplification kappa_h = |row h of A^-1| = %.2e  (h moves by eps*kappa_h for a residual error eps)'%kh)
print('step bound: noise 1e-16/sigma_min = %.1e'%(1e-16/sv[-1]))
np.save('sv_%d_%g_%d_%d.npy'%(k,D,S,N),sv)
Pn=lambda v:[np.linalg.norm(v[off[j]:off[j+1]]) for j in range(S)]
for i in (1,2,3):
    v=Vt[-i]; print('vec',i,'norm by piece',' '.join('%.2f'%a for a in Pn(v)))
    j=int(np.argmax(Pn(v))); x=s.f[j].X; w=v[off[j]:off[j+1]]; q=np.argsort(-abs(w))[:6]; print('   piece',j,'largest entries at X',' '.join('%.3g:%.2f'%(x[a],w[a]) for a in q))
    u=U[:,-i]; print('   left vec norm by row block',' '.join('%.2f'%np.linalg.norm(u[off[j]:off[j+1]]) for j in range(S)))
