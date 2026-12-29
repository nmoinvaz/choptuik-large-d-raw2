from e1 import *
nt,w,N,k,D,r=fitrun(4,1e9,"own",8,6,1.0,2.0,0.5)
print(nt,w)
for q in sorted(set(k)):
    m=k==q; i=np.argmax(abs(r[m])); print(int(q),m.sum(),f"max {abs(r[m]).max():.4f} at D {D[m][i]:.3f}")
q=1; m=k==q
for Dv,rv in zip(D[m],r[m]): print(f"{Dv:9.3f} {rv:+.4f}",end=" | ")
