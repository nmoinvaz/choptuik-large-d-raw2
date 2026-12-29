import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def lag(x,t):
    w=np.ones(len(x))
    for j in range(len(x)):
        for m in range(len(x)):
            if m!=j: w[j]*=(t-x[m])/(x[j]-x[m])
    return w
def dstencil(x,i):
    w=len(x); d=np.zeros(w)
    for j in range(w):
        if j==i: d[j]=sum(1/(x[i]-x[m]) for m in range(w) if m!=i)
        else:
            num=np.prod([x[i]-x[m] for m in range(w) if m!=j and m!=i]); den=np.prod([x[j]-x[m] for m in range(w) if m!=j])
            d[j]=num/den
    return d
def build(n,K,w,lo,qs=6,qlo=2):
    h=1.0/K; r=np.arange(K+1)*h; m=K+1
    D=np.zeros((m,m))
    for i in range(m):
        s=min(max(i-lo,0),m-w)
        D[i,s:s+w]=dstencil(r[s:s+w],i-s)
    xg,wg=leggauss(8)
    rows=[]
    for k in range(m-1):
        s=min(max(k-qlo,0),m-qs)
        half=(r[k+1]-r[k])/2
        row=np.zeros(m)
        for q in range(8):
            t=r[k]+half*(1+xg[q])
            row[s:s+qs]+=half*wg[q]*t**(n/2-1)*0.5*lag(r[s:s+qs],t)
        rows.append(row)
    Phid=np.zeros((m,m)); Phid[0]=0.5*np.eye(m)[0]; run=np.zeros(m)
    for k in range(m-1):
        run=run+rows[k]; Phid[k+1]=(n/2)*run/r[k+1]**(n/2)
    A=(Phid@D)+0.5*D; A[0]=D[0]
    return A
n=float(sys.argv[1]); K=int(sys.argv[2])
for w,lo in [(3,1),(3,0),(3,2),(5,2),(5,1),(5,0),(5,3),(5,4),(7,3),(7,2),(7,1),(2,0),(2,1)]:
    if w==2: pass
    A=build(n,K,w,lo,qlo=min(lo,2))
    ev=np.linalg.eigvals(A)
    print('n',n,'K',K,'deriv w',w,'lo',lo,'maxRe %.3f'%ev.real.max(),'(K*%.3f)'%(ev.real.max()/K))
