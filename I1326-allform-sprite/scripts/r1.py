from ev import *
B=data(4,70); k,D,d=B.T; n=D-2
d8=np.array([ST[int(q)] for q in k])
C,c,c2,I,J,st,cn,pv=15.,0.8,1.,7,5,.5,1.5,.5
base=np.sqrt(d8**2+(C*k/n**1.5/(1+cn/n**2))**2); t=np.log(d/base)
x=k/n;u=x/(x+c);v=(1/k+c2/n)**pv
tm=terms(I,J,st);P=design(u,v,tm)
co=np.linalg.lstsq(P,t,rcond=1e-13)[0]; r=100*(P@co-t)
print(len(tm),abs(r).max())
for q in sorted(set(k)):
    m=k==q; i=np.argmax(abs(r[m])); print(int(q),m.sum(),f"max {abs(r[m]).max():.4f} at D {D[m][i]:.3f}", f"base misses {100*abs(t[m]).max():.1f}")
