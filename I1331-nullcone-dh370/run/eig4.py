import numpy as np, sys
from numpy.polynomial.legendre import leggauss
exec(open('eig2.py').read().split("def build")[0])
def build(n,K,w,lo,qs=6,qlo=2,alpha=1.0,cen='self'):
    h=1.0/K; r=np.concatenate([[0],(np.arange(K)+alpha)*h]); m=K+1
    D=np.zeros((m,m))
    for i in range(m):
        s=min(max(i-lo,0),m-w)
        D[i,s:s+w]=dstencil(r[s:s+w],i-s)
    xg,wg=leggauss(8)
    Phid=np.zeros((m,m)); Phid[0,0]=0.5; run=np.zeros(m)
    for k in range(m-1):
        s=min(max(k-qlo,0),m-qs)
        half=(r[k+1]-r[k])/2; row=np.zeros(m)
        for q in range(8):
            t=r[k]+half*(1+xg[q])
            row[s:s+qs]+=half*wg[q]*t**(n/2-1)*0.5*lag(r[s:s+qs],t)
        run=run+row; Phid[k+1]=(n/2)*run/r[k+1]**(n/2)
    A=(Phid@D)+0.5*D
    if cen=='self': A[0]=D[0]
    else:
        s=1; d=dstencil(r[1:1+w],0); # derivative at r_1 position replaced: evaluate at 0 via lagrange derivative
        # derivative at t=0 of polynomial through nodes 1..w
        x=r[1:1+w]; row=np.zeros(m)
        for j in range(w):
            num=sum(np.prod([0-x[mm] for mm in range(w) if mm!=j and mm!=k]) for k in range(w) if k!=j)
            row[1+j]=num/np.prod([x[j]-x[mm] for mm in range(w) if mm!=j])
        A[0]=row
    return A
if __name__=='__main__':
    n=10.0
    for cen in ('self','ext'):
      for w,lo in [(5,2),(5,1),(7,3),(7,2),(7,1),(6,2),(6,1)]:
        res=[]
        for K in (100,200,400):
            mx=max(np.linalg.eigvals(build(n,K,w,lo,qlo=min(lo,2),alpha=a,cen=cen)).real.max() for a in (0.5,0.75,1.0,1.25,1.5))
            res.append(mx)
        print(cen,'w',w,'lo',lo,np.round(res,3))
