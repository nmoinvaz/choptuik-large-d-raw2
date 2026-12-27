import sys,time,math
sys.path.insert(0,'~/wwinding/solver/newmath')
sys.argv=['x','--prec=500']
import no_echo_modes as nm, no_echo as ne
D=12;n=D-2
out={}
for K in (100,125):
    r=nm.strength(n,1,K); B=nm.back(n,r,K); f=lambda l: nm.mode(B,l,K)
    t=time.time(); zs=nm.real_modes(f,-40,-5.0,0.1); out[K]=zs; print(K,len(zs),[round(z,5) for z in zs],"%.0fs"%(time.time()-t),flush=True)
