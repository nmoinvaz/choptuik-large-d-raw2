import sys, time, pickle, numpy as np, multiprocessing as mp
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st, cone_match as cm
from cone_match_bg import Background
STATE=sys.argv[1]; J=int(sys.argv[2]); OUT=sys.argv[3]; OJ=sys.argv[4] if len(sys.argv)>4 else None
bg=Background(STATE)
t0=time.time()
m=sm.Mode(bg,2,J,guess=complex(sys.argv[5]) if len(sys.argv)>5 else -0.0118+0.5384j)
print("mode",m.lam,time.time()-t0,flush=True)
o=sm.Orders.__new__(sm.Orders)
o.m=m; o.ls=[0,2,4]; o.N=4; o.rho=0.02; o.q=m.p.q
o.th,o.wt,o.Ys,o.P=st.projectors(m.p.q,8,o.ls)
o.cc=sm.mode_cone_coef(m)
if OJ and __import__('os').path.exists(OJ): o.res=pickle.load(open(OJ,'rb'))[0]
else:
    sm._JOB=o
    pts=[("n",i) for i in range(len(m.xs))]+[("c",j) for j in range(len(m.p.circle))]
    with mp.get_context("fork").Pool(6) as pool: res=pool.map(sm._orders_job,pts,chunksize=8)
    o.res=dict(zip(pts,res))
    if OJ: pickle.dump((o.res,),open(OJ,'wb'))
print("orders",time.time()-t0,flush=True)
p4=cm.Problem(bg,4,J=J,h=m.p.h,us=m.p.us,ku=m.p.ku); p4.build()
P={2:m.p,4:p4}
import os
SP='st%d.pkl'%J
if os.path.exists(SP): o.__dict__.update(pickle.load(open(SP,'rb')))
else:
    for l in (2,4): o.static(P[l],l)
    pickle.dump({k:v for k,v in o.__dict__.items() if isinstance(k,tuple) and k[0]=='static'},open(SP,'wb'))
print("static",time.time()-t0,flush=True)
lam=m.lam; delta=2*lam.real
jobs=[(l,ab) for l in (2,4) for ab in ((2,0),(1,1))]
def run(j):
    l,ab=j
    nu=2*lam if ab==(2,0) else delta
    s=sm.sourced(o,P[l],l,ab,nu)
    print("solved",l,ab,time.time()-t0,"sing",s.sing[-1]/s.sing[0],flush=True)
    return s
with mp.get_context("fork").Pool(4) as pool: sols=pool.map(run,jobs)
g={}
for (l,ab),s in zip(jobs,sols): g.setdefault(ab,{})[l]=s.bind(P[l])
pickle.dump((lam,g),open(OUT,'wb'))
res=sm.check_order2(o,g,[0.05,0.2,0.4,0.55,0.7,0.84])
for k,v in res.items(): print(k,"residual %.3e source %.3e ratio %.2e"%(v[0],v[1],v[0]/v[1]),flush=True)
print("done",time.time()-t0)
