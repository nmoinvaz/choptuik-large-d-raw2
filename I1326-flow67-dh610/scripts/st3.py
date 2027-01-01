import sys; ARGS=sys.argv[1:]
# copy of st2.py: EPS 0, tight stop, start h scaled by HSCALE, file tagged
from st2 import *
import dsf
if __name__=='__main__':
    k,D,S,N=int(ARGS[0]),float(ARGS[1]),int(ARGS[2]),int(ARGS[3]); rt=float(ARGS[4]); it=int(ARGS[5]); hs=float(ARGS[6]); tag=ARGS[7]; dsf.KN=int(ARGS[8]) if len(ARGS)>8 else 20
    F=FromState((k,D)); h0=F.d.h; t=time.time(); P=Problem(D-2,F,h0*hs,S,N=N,rtol=rt); Problem.show=False; Problem.eps=0.; Problem.bigtol=float(ARGS[9]) if len(ARGS)>9 else 1e-10
    r=P.residual(); print('state h %.12f start h %.12f; pieces %d points'%(h0,P.h,S),[f.M for f in P.f],'start residual %.1e'%max(abs(v).max() for v in r),'%.0f s'%(time.time()-t),flush=True)
    ok=P.newton(it=it); r=P.residual(); print('RESULT k %d D %g S %d N %d rtol %g hscale %g converged %s h %.12f final residual %.2e'%(k,D,S,N,rt,hs,ok,P.h,max(abs(v).max() for v in r)),flush=True)
    np.savez('dsf_%s.npz'%tag,h=P.h,X=np.array([f.X for f in P.f],dtype=object),H=np.array(P.H,dtype=object),X1=[f.g.X1 for f in P.f],n=D-2,N=N,ok=ok,allow_pickle=True)
