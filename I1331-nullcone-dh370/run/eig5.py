import numpy as np, sys
from math import comb
exec(open('eig4.py').read().split("if __name__")[0])
def diss(m,K,eps,p=6,skipc=0):
    S=np.zeros((m,m)); c=[(-1)**j*comb(p,j) for j in range(p+1)]
    for i in range(m):
        s=min(max(i-p//2,skipc),m-p-1)
        for j in range(p+1): S[i,s+j]+=c[j]
    return -(eps/ (2**p) )*K*S*(1 if (p//2)%2==0 else -1)*(-1)**0 
n=10.0
for p in (6,4):
  for eps in (0.0,0.1,0.3,1.0):
    for w,lo in [(5,2),(5,1)]:
        res=[]
        for K in (100,200,400):
            m=K+1; mx=-1e9
            for a in (0.5,1.0,1.5):
                A=build(n,K,w,lo,qlo=min(lo,2),alpha=a)
                S=diss(m,K,eps,p,skipc=1)
                mx=max(mx,np.linalg.eigvals(A+S).real.max())
            res.append(mx)
        print('p',p,'eps',eps,'w',w,'lo',lo,np.round(res,3))
