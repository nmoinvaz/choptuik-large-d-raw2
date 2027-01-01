import sys; ARGS=sys.argv[1:]
# monodromy multipliers of a saved solution: the ones nearest the unit circle, and the largest
from ext import *
b=Sol(ARGS[0]); S=b.S; q=b.h/S; M=np.eye(b.f[0].M)
for j in range(S):
    f=b.f[j]; y,st=f.evolve(b.H[j],q,1e-12); Z=f.evolve(b.H[j],0,steps=st,tangent=True); k=(j+1)%S; I=imat(f,b.f[k]); M=(I@Z[:,1:]*(1 if k else -1))@M
w=np.linalg.eigvals(M); a=abs(w); print('h',b.h,'M',len(w))
print('nearest |w|=1:',' '.join('%.4g%+.2gi'%(v.real,v.imag) for v in w[np.argsort(abs(a-1))[:14]]))
print('largest:',' '.join('%.4g%+.2gi'%(v.real,v.imag) for v in w[np.argsort(-a)[:8]]))
print('count |w|>0.5: %d >1e-3: %d'%((a>.5).sum(),(a>1e-3).sum()))
