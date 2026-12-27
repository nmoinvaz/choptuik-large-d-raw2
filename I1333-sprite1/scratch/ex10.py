import sys,time,math
sys.path.insert(0,'~/wwinding/solver/newmath')
D=float(sys.argv[1]);j=int(sys.argv[2]);K=int(sys.argv[3]);lo=float(sys.argv[4])
sys.argv=['x','--prec=400']
import no_echo_modes as nm, no_echo as ne
n=D-2
res={}
for KK in (K,K*5//4):
    r=nm.strength(n,j,KK); B=nm.back(n,r,KK); f=lambda l: nm.mode(B,l,KK)
    res[KK]=nm.real_modes(f,lo,-0.5,0.1)
    Q=float(r)**2/n; N=n/(2*(1-Q))
    print("D",D,"j",j,"K",KK,"Q %.4f N %.4f"%(Q,N),flush=True)
a,b=res[K],res[K*5//4]
print("zeros K    :",[round(z,4) for z in a]); print("zeros 5K/4 :",[round(z,4) for z in b])
st=[z for z in a if any(abs(z-y)<1e-6 for y in b)]
print("stable: lowest",min(st) if st else None, "nu there", (N-1-min(st)/(1-Q)) if st else None, "K/2",K/2)
