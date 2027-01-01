import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from proto import *
b=Sol(sys.argv[1]); eps=float(sys.argv[2]); w,V=modes(b); f0,H0=b.at(0.); v1=V[:,0].real; v2=V[:,1].real
for k in range(int(sys.argv[3])):
    a=2*math.pi*k/int(sys.argv[3]); H=H0+eps*(math.cos(a)*v1+math.sin(a)*v2); t=time.time(); e=Evo(b.n,f0,H); r=e.run(float(sys.argv[4]))
    print('a %.3f %-9s s %.2f  min g %.3f  %.1fs'%(a,r,e.s,min(x[4] for x in e.rec),time.time()-t),flush=True)
