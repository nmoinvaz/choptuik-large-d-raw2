import sys, time, os, pickle, copy, numpy as np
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
p0=sm.Round(bg,J=J,h=m.p.h,ku=m.p.ku)
p0.gc,p0.gs=p0.grid_centre(),p0.grid_cone(); p0._pre=pickle.load(open('round%d.pkl'%J,'rb'))
theta=2*np.pi*np.arange(p0.ncirc)/p0.ncirc; p0.circle=p0.rho*np.exp(1j*theta)
P[0]=p0
o.__dict__.update(pickle.load(open('st%d.pkl'%J,'rb')))
lam,g=pickle.load(open(GJ,'rb'))
for ab in g:
    for l in g[ab]: g[ab][l].bind(P[l])
print("loaded",time.time()-t0,flush=True)
o3=sm.third_order(o,g)
print("third",time.time()-t0,flush=True)
d=sm.pole_data(o3)
print("sv M(lam)",d["sv"][-3:]/d["sv"][0],"delta",d["delta"])
print("scale",d["scale"],"misfit",d["misfit"],flush=True)
print("c_ell",d["c_ell"],"c_fd",d["c_fd"],"c_proj",d["c_proj"],time.time()-t0,flush=True)
pickle.dump({k:v for k,v in d.items() if k!="solved"},open("c%dv2.pkl"%J,"wb"))
xs=[0.2,0.4,0.55,0.84]
a0=d["c_ell"]/d["delta"]
U,sv,Vh=np.linalg.svd(d["M0"])
# wrong lambda: left null vector of M at lam + 0.01 (mode kept)
mw=sm.pole_data.__wrapped__ if hasattr(sm.pole_data,"__wrapped__") else None
def lres(tag,**kw):
    r=sm.check_order3(o3,g,d["solved"],xs,**kw)
    print(tag," ".join("x%.2f %.2e/%.2e=%.1e"%(x,a,b,a/b) for x,(a,b) in r.items()),flush=True)
lres("g21 as solved")
lres("no third  ",mutate="nothird")
lres("pole +10% ",a_pole=0.1*a0)
lres("pole -10% ",a_pole=-0.1*a0)
lres("pole  x2  ",a_pole=1.0*a0)
print("done3",time.time()-t0,flush=True)
