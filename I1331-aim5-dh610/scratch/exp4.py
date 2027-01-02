import sys, time, math, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/matter')
import border_second as B
sol='/home/nathan/Source/out-aim5/in/flow-low-mm5_s1_4_G2.txt'
N=int(sys.argv[1]); adaptive=float(sys.argv[2]) if len(sys.argv)>2 else None
ref=B.Reference(sol,N)
start=B.start_fn(ref.o,1.0)
t0=time.time()
h,(lo,ra),(hi,rb)=B.bisect(start,1-1e-3,1+1e-3,N,ref,adaptive=adaptive)
print('time',time.time()-t0)
print('border',lo,hi,hi-lo)
d,r=B.difference_growth(ra,rb)
print('diff',d); print('ratios',r)
print('zeros lo',len(ra['t']),'hi',len(rb['t']))
for x in (ra,rb): print(x['status'],x['last'],np.round(x['top'],4))
for s in (ra,rb):
    print('gap ratios',np.array(s['u'][1:])/np.array(s['u'][:-1]))
print('hist last ten each side:')
for side in ('disp','hole'):
    for e in [e for e in h if e['out']==side][-10:]: print(side,repr(e['q']),e['n'],e['last'])
