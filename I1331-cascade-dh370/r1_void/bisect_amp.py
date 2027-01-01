from proto import *
import os
b=Sol(sys.argv[1]); lo,hi=float(sys.argv[2]),float(sys.argv[3]); smax=float(sys.argv[4]); out=sys.argv[5]; nit=int(os.environ.get('NIT','60'))
Evo.fine=float(os.environ.get('FINE','.45')); rt=float(os.environ.get('RTOL','1e-10')); ds=float(os.environ.get('DS','.02'))
w,V=modes(b); f0,H0=b.at(0.); v1=V[:,0].real
def go(x):
    e=Evo(b.n,f0,H0+x*v1,rtol=rt); e.run(smax,ds); return e
elo,ehi=go(lo),go(hi); print('ends',elo.out,ehi.out,flush=True)
assert elo.out!=ehi.out and 'open' not in (elo.out,ehi.out) and 'fail' not in (elo.out,ehi.out)
for i in range(nit):
    mid=.5*(lo+hi)
    if mid in(lo,hi): break
    em=go(mid)
    if em.out==elo.out: lo,elo=mid,em
    elif em.out==ehi.out: hi,ehi=mid,em
    else: print('it',i,mid,em.out,'stop'); break
    print('it %d %.17g %s s_lo %.2f s_hi %.2f'%(i,mid,em.out,elo.s,ehi.s),flush=True)
np.savez(out,lo=lo,hi=hi,reclo=np.array(elo.rec),rechi=np.array(ehi.rec),outlo=elo.out,outhi=ehi.out)
