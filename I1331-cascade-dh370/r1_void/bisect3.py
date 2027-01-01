from proto import *
import os
b=Sol(sys.argv[1]); eps=float(sys.argv[2]); lo,hi=float(sys.argv[3]),float(sys.argv[4]); smax=float(sys.argv[5]); out=sys.argv[6]
nit=int(os.environ.get('NIT','60')); sh=float(os.environ.get('SHIFT','0'))
Evo.fine=float(os.environ.get('FINE','.45')); Evo.ratio=float(os.environ.get('RATIO','1.5')); Evo.NN=int(os.environ.get('NN','16')); rt=float(os.environ.get('RTOL','1e-10')); ds=float(os.environ.get('DS','.02')); ish=int(os.environ.get('ISH','3'))
w,V=modes(b); f0,H0=b.at(0.); v1=V[:,0].real; v2=V[:,1].real; vs=V[:,ish].real
def go(a):
    e=Evo(b.n,f0,H0+eps*(math.cos(a)*v1+math.sin(a)*v2)+sh*vs,rtol=rt); e.run(smax,ds); return e
elo,ehi=go(lo),go(hi); print('ends',elo.out,ehi.out,flush=True)
assert elo.out!=ehi.out and elo.out in('horizon','dispersal') and ehi.out in('horizon','dispersal')
for i in range(nit):
    mid=.5*(lo+hi)
    if mid in(lo,hi): break
    em=go(mid)
    if em.out==elo.out: lo,elo=mid,em
    elif em.out==ehi.out: hi,ehi=mid,em
    else: print('it',i,mid,em.out,'stop'); break
    print('it %d %.17g %s s_lo %.2f s_hi %.2f'%(i,mid,em.out,elo.s,ehi.s),flush=True)
np.savez(out,lo=lo,hi=hi,reclo=np.array(elo.rec),rechi=np.array(ehi.rec),outlo=elo.out,outhi=ehi.out,shift=sh)
