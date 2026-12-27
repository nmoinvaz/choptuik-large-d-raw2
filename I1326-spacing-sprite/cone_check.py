import sys,time,numpy as np,gmpy2
sys.path.insert(0,'solver/cauchy')
import outer_patch as O
name=sys.argv[1]
t=time.time()
o=O.Outer(name,128)
b,m,K,p=o.cone_series(2)
n=float(o.n); M=o.M; Delta=float(o.Delta)
f=lambda a: np.array([float(x) for x in a])
B0,B1=f(b[0]),f(b[1]); M0,M1=f(m[0]),f(m[1]); P0,P1=f(p[0]),f(p[1])
np.savez(sys.argv[2],n=n,Delta=Delta,B0=B0,B1=B1,M0=M0,M1=M1,P0=P0,P1=P1)
print(name,'n',n,'Delta',Delta,'time',time.time()-t,'b0/(n/(n-1))',B0[:3]*(n-1)/n,'p0',P0[:3])
