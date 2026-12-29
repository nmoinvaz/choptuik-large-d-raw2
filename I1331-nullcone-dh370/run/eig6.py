import numpy as np
exec(open('eig4.py').read().split("if __name__")[0])
K=100
for w,lo in [(5,2),(5,1)]:
  for a in (0.5,1.0):
    A=build(10.0,K,w,lo,qlo=min(lo,2),alpha=a)
    ev,V=np.linalg.eig(A); k=ev.real.argmax()
    v=np.abs(V[:,k]); v/=v.max()
    idx=np.argsort(-v)[:6]
    print(w,lo,a,'ev',ev[k],'peak nodes',idx,np.round(v[idx],3))
