"""lock_square.py [OUT.csv]: near a lock, the square of what separates the pair: + (half the split of the growth)^2 when locked, - (its frequency less the lock's)^2 when it swings.
One analytic function of D if the lock is a square-root meeting; its zeros are the edges.  Data: draw_map3.py's points (unreviewed)."""
import os,sys,csv,io,contextlib
import numpy as np
K=os.path.expanduser('~/Source/choptuik-coordinator-kit/n3/gap1060'); sys.path.insert(0,K); os.chdir(K); A=sys.argv; sys.argv=A[:1]
with contextlib.redirect_stderr(io.StringIO()): import draw_map3 as M
w=M.om; out=[]
def sq(rows,lock,lo,hi):
    by={}
    for D,re,y,s in rows:
        if lo<=D<=hi: by.setdefault(round(D,4),[]).append((re,abs(y-lock)*w(D)))
    r=[]
    for D,v in sorted(by.items()):
        v.sort(); L=[a for a in v if a[1]<2e-3*w(D)]
        if len(L)>=2: r.append((D,(L[-1][0]-L[0][0])**2/4,'locked',(L[-1][0]+L[0][0])/2))
        else: a=min(v,key=lambda t:t[1]); r.append((D,-a[1]**2,'swings',a[0]))
    return r
SPOTS=dict(A=(M.blue,1 if False else 0,4.6,5.2),B=(M.orange,1,5.6,6.4),C=(M.blue+M.part,1,9,15.5),D=(M.orange+M.part2,0,25,41))
for n,(rows,lock,lo,hi) in SPOTS.items():
    best=None
    for lk in (0,1):
        r=sq(rows,lk,lo,hi)
        if any(q[2]=='locked' for q in r) and (best is None or sum(q[2]=='locked' for q in r)>sum(q[2]=='locked' for q in best[1])): best=(lk,r)
    lk,r=best; print(n,'lock at','flipped' if lk else 'same'); 
    for q in r: print(f'   D {q[0]:8.4f}  square {q[1]:+.6f}  {q[2]:7s} mean rate {q[3]:+.4f}'); out.append((n,lk,*q))
if len(A)>1: csv.writer(open(A[1],'w'),lineterminator='\n').writerows([('spot','lock','D','square','state','mean_rate')]+out)
