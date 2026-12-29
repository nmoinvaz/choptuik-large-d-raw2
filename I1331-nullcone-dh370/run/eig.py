import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def lag(x,t):
    w=np.ones(len(x))
    for j in range(len(x)):
        for m in range(len(x)):
            if m!=j: w[j]*=(t-x[m])/(x[j]-x[m])
    return w
def deriv5(x,i):
    d=np.zeros(5)
    for j in range(5):
        if j==i: d[j]=sum(1/(x[i]-x[m]) for m in range(5) if m!=i)
        else:
            num=np.prod([x[i]-x[m] for m in range(5) if m!=j and m!=i]); den=np.prod([x[j]-x[m] for m in range(5) if m!=j])
            d[j]=num/den
    return d
def build(n,K,mode='std'):
    h=1.0/K; r=np.arange(K+1)*h; m=K+1
    D=np.zeros((m,m))
    for i in range(m):
        s=min(max(i-2,0),m-5)
        D[i,s:s+5]=deriv5(r[s:s+5],i-s)
    xg,wg=leggauss(8)
    L=np.zeros((m,m))
    L[0]=0.5*D[0]*0  # phid0 = 0.5 phir0 handled below
    # cumulative weights: W[k] maps phir -> int over interval k of s^{n/2-1} 0.5 phir ds
    cum=np.zeros((m,m))
    acc=np.zeros(m)
    rows=[]
    for k in range(m-1):
        s=min(max(k-2,0),m-6)
        half=(r[k+1]-r[k])/2
        row=np.zeros(m)
        for q in range(8):
            t=r[k]+half*(1+xg[q])
            row[s:s+6]+=half*wg[q]*t**(n/2-1)*0.5*lag(r[s:s+6],t)
        rows.append(row)
    c=np.zeros(m)
    Phid=np.zeros((m,m))
    Phid[0]=0.5*np.eye(m)[0]
    run=np.zeros(m)
    for k in range(m-1):
        run=run+rows[k]
        Phid[k+1]=(n/2)*run/r[k+1]**(n/2)
    return r,D,Phid
n=float(sys.argv[1]); K=int(sys.argv[2])
r,D,Phid=build(n,K)
A=(Phid@D)+0.5*D
A[0]=D[0]
ev=np.linalg.eigvals(A)
print('n',n,'K',K,'max Re',ev.real.max(),'at',ev[ev.real.argmax()],'min Re',ev.real.min(), 'scale 1/h',K)
