import sys, time, os, pickle, copy, numpy as np, multiprocessing as mp
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st, cone_match as cm
from cone_match_bg import Background
STATE=sys.argv[1]; J=int(sys.argv[2]); LAM=complex(sys.argv[3]); OJ=sys.argv[4]; GJ=sys.argv[5]
bg=Background(STATE)
t0=time.time()
m=sm.Mode(bg,2,J,guess=LAM)
o=sm.Orders.__new__(sm.Orders)
o.m=m; o.ls=[0,2,4]; o.N=4; o.rho=0.02; o.q=m.p.q
o.th,o.wt,o.Ys,o.P=st.projectors(m.p.q,8,o.ls)
o.cc=sm.mode_cone_coef(m)
o.res=pickle.load(open(OJ,'rb'))[0]
p4=cm.Problem(bg,4,J=J,h=m.p.h,us=m.p.us,ku=m.p.ku); p4.build()
P={2:m.p,4:p4}
o.__dict__.update(pickle.load(open('st%d.pkl'%J,'rb')))
lam,g=pickle.load(open(GJ,'rb'))
for ab in g:
    for l in g[ab]: g[ab][l].bind(P[l])
print("loaded",time.time()-t0,flush=True)
p0=sm.Round(bg,J=J,h=m.p.h,ku=m.p.ku)
p0.gc,p0.gs=p0.grid_centre(),p0.grid_cone(); p0._pre=pickle.load(open('round%d.pkl'%J,'rb'))
theta=2*np.pi*np.arange(p0.ncirc)/p0.ncirc; p0.circle=p0.rho*np.exp(1j*theta)
delta=2*lam.real
for ab,nu in (((2,0),2*lam),((1,1),delta)):
    s=sm.sourced0(o,p0,ab,nu)
    print("round solved",ab,"sing",s.sing[-3:]/s.sing[0],time.time()-t0,flush=True)
    g[ab][0]=s.bind(p0) if hasattr(s,'bind') else s
pickle.dump((lam,g),open('g%d_all.pkl'%J,'wb'))
res=sm.check_order2(o,g,[0.2,0.4,0.55,0.84])
for k,v in res.items(): print(k,"residual %.3e source %.3e ratio %.2e"%(v[0],v[1],v[0]/v[1]),flush=True)
print("done",time.time()-t0)
