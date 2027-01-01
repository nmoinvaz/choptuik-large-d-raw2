from proto import *
import os
Evo.fine=float(os.environ.get('FINE','.45'))
b=Sol(sys.argv[1]); eps=float(sys.argv[2]); lo,hi=float(sys.argv[3]),float(sys.argv[4]); smax=float(sys.argv[5]); out=sys.argv[6]
w,V=modes(b); f0,H0=b.at(0.); v1=V[:,0].real; v2=V[:,1].real
def go(a):
    H=H0+eps*(math.cos(a)*v1+math.sin(a)*v2)+float(os.environ.get('SHIFT','0'))*V[:,3].real; e=Evo(b.n,f0,H,rtol=float(os.environ.get('RTOL','1e-9'))); e.run(smax); return e
elo,ehi=go(lo),go(hi); print('ends',elo.out,ehi.out,flush=True)
for i in range(60):
    mid=.5*(lo+hi)
    if mid in(lo,hi): break
    em=go(mid)
    if em.out==elo.out: lo,elo=mid,em
    else: hi,ehi=mid,em
    print('it %d %.17g %s s_lo %.2f s_hi %.2f'%(i,mid,em.out,elo.s,ehi.s),flush=True)
np.savez(out,lo=lo,hi=hi,reclo=np.array(elo.rec),rechi=np.array(ehi.rec),outlo=elo.out,outhi=ehi.out)
