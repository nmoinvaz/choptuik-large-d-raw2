import sys,time,math
sys.path.insert(0,'~/wwinding/solver/newmath')
D=None;j=int(sys.argv[2]);K=int(sys.argv[3]);lo=float(sys.argv[4])
sys.argv=['x','--prec=400']
import no_echo_modes as nm, no_echo as ne
n=None
res={}
for KK in (K,K*5//4):
    r=nm.strength(n,j,KK); B=nm.back_inf(r,KK); f=lambda l: nm.mode_inf(B,l,KK)
    res[KK]=nm.real_modes(f,lo,-0.5,0.1)
    Q=N=0
    print("inf j",j,"K",KK,float(r),flush=True)
a,b=res[K],res[K*5//4]
print("zeros K    :",[round(z,4) for z in a]); print("zeros 5K/4 :",[round(z,4) for z in b])
st=[z for z in a if any(abs(z-y)<1e-6 for y in b)]
print("stable: lowest",min(st) if st else None,  "K/2",K/2)
