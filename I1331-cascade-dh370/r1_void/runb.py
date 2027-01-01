from proto import *
import os
b=Sol(sys.argv[1]); eps=float(sys.argv[2]); a=float(sys.argv[3]); smax=float(sys.argv[4]); ds=float(sys.argv[5]); out=sys.argv[6]
Evo.fine=float(os.environ.get('FINE','.45')); Evo.ratio=float(os.environ.get('RATIO','1.5')); Evo.NN=int(os.environ.get('NN','16'))
w,V=modes(b); f0,H0=b.at(0.); v1=V[:,0].real; v2=V[:,1].real
H=H0+eps*(math.cos(a)*v1+math.sin(a)*v2)
e=Evo(b.n,f0,H,rtol=float(os.environ.get('RTOL','1e-10'))); t=time.time(); e.run(smax,ds); print(e.out,e.s,time.time()-t,flush=True)
np.savez(out,rec=np.array(e.rec),out=e.out)
