import os, sys, numpy as np, scipy.linalg as sla
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_colloc as sc, size_match as sm, size_term as st
from cone_match_bg import Background
bg=Background(sys.argv[1]); J=int(os.environ.get("JJ","4")); N=int(os.environ.get("NN","20")); b=float(os.environ.get("BB","0.04"))
mode=None
if os.environ.get("SHOOT"):
    mode=sm.Mode(bg,2,J,ku=36,guess=complex(os.environ["L0"]),tol=1e-12)
col=st.Colloc(bg,2,J=J,N=N,b=b); col.pr.circle=np.array([],float)
lam=col.eig(complex(os.environ.get("L0","0.116+0.5569j"))); u=col.u*1000
if mode is not None:
    s,mis=sc.match_scale(col,col.u,mode); u=s*col.u; print('scale',s,mis)
print("lam",lam)
cm=sc.ColMode(col,u,lam)
if mode is not None:
    for x,v in sm.first_check(mode,(0.2,0.5,0.8),inband=True).items(): print('shoot',x,{k:float('%.2e'%w) for k,w in v.items()})
fc=sm.first_check(cm,(0.2,0.5,0.8),inband=True)
for x,v in fc.items(): print('first',x,{k:float('%.2e'%w) for k,w in v.items()})
if os.environ.get("ONLY1"): sys.exit()
o=sm.Orders(cm,procs=2)
if os.environ.get('GT'):
    col=st.Colloc(bg,2,J=J,N=N,b=b,eqs=('E1','E2','C','G','T','W')); col.pr.circle=np.array([],float)
stat=o.static(col.pr,2,2)
nu=2*lam
d=2*lam.real
g={}
for ab,nu in (((2,0),2*lam),((1,1),d)):
    s_,r=sc.solve_second(o,col,stat,2,ab,nu,os.environ.get("MUT")); g[ab]={2:s_}
if os.environ.get("L4"):
    col4=st.Colloc(bg,4,J=J,N=N,b=b); col4.pr.circle=np.array([],float)
    stat4=o.static(col4.pr,4,2)
    for ab,nu in (((2,0),2*lam),((1,1),d)):
        s4,r4=sc.solve_second(o,col4,stat4,4,ab,nu,None); g[ab][4]=s4
        S=s4.sol
        print('l4',ab,'y',np.abs(S.y).max(),'yx',np.abs(S.yx).max(),'yxx',np.abs(S.yxx).max())
        for i in (0,5,10,20,30,40,50,60,63):
            print(' node',i,col4.x[i],np.abs(S.y[i]).max(),np.abs(S.yx[i]).max(),np.abs(S.yxx[i]).max())
def cons(S,col,name):
    pr=col.pr
    sp=np.array([np.concatenate([st.xderivs(col.x,col.p[f],col.Ds,col.D2s,1)[i]@np.zeros(1) for f in ()]) for i in range(0)]) if False else None
cm_sol=cm.sol
for name,S in (('mode',cm_sol),('g20',g[(2,0)][2].sol),('g11',g[(1,1)][2].sol)):
    print(name,'ColSol has spec?',hasattr(S,'spec'))
    if hasattr(S,'spec'):
        pr=col.pr
        for k,fn in enumerate(('H1','H2','K','chi','z')):
            sl=slice(pr.off[k],pr.off[k+1])
            e=np.abs(S.spec[:,sl]-S.yx[:,sl]).max(1)/np.maximum(np.abs(S.yx[:,sl]).max(1),1e-300)
            print(' ',fn,'rel spec-vs-Ay+b at nodes (every 8th):',np.array2string(e[::8],precision=1))
from size_match import *
def pername(o,g,x,ab,N=4,rho=0.02):
    m=o.m; p=m.p; e1,e2=ring2(N,rho)
    i=int(np.argmin(np.abs(m.xs-x))); xx=float(m.xs[i])
    y,yx,yxx=m.derivs(i)
    F1=mode_slots(p,m.lam,xx,y,yx,yxx)
    sets=[(e1,{f:{2:s} for f,s in F1.items()}),(e2,{f:{2:s} for f,s in conj_slots(F1).items()})]
    coef={(2,0):e1*e1,(1,1):e1*e2}[ab]
    G=second_slots(g[ab][2],i)
    sets.append((coef,{f:{2:s} for f,s in G.items()}))
    _,_,bgd=st.background_dict(p.bg,xx)
    pr=residual_of(bgd,xx,sets,o.th,o.Ys,o.P,p.q,o.ls)
    src=o.stack_cache(ab,2)
    print('x',xx,ab)
    for nm,v in pr[2].items():
        print('  %-6s residual %.3e source %.3e'%(nm,lowmax(cauchy2(v,N,ab[0],ab[1],rho),p.J),lowmax(src[nm][i],p.J)))
for x in (0.4,0.8):
    pername(o,g,x,(2,0))
chk=sm.check_order2(o,g,(0.2,0.4,0.6,0.7,0.8,0.9))
for k,v in chk.items(): print(k,v[0],v[1])
