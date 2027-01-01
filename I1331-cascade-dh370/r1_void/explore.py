import sys,time,numpy as np
sys.path.insert(0,'/home/nathan/Source/out-cascade/in/flow')
from ext import *
import dsf
b=Sol(sys.argv[1]); print('h',b.h,'S',b.S,'M',[f.M for f in b.f])
f,H=b.at(0.); t=time.time()
print('center',H[0],'core',f.core(H))
s=0.; fine=.45
for k in range(int(sys.argv[2])):
    t0=time.time(); H,st=f.evolve(H,0.25,1e-9); s+=.25
    Hs=b.at(s)[1]; f_s=b.at(s)[0]
    c=min(f.core(H),1.); f2=flow(b.n,c*fine,1.5,b.N)
    if f2 is not f: H=imat(f,f2)@H; f=f2
    f_s,Hs=b.at(s); d=abs(imat(f_s,f)@Hs-H).max()
    print('s %.2f M %d core %.3f H0 %.5f dev %.2e steps %d %.1fs'%(s,f.M,c,H[0],d,len(st),time.time()-t0),flush=True)
