import sys, pickle, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st
from size_match import *
S='/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz'
ch=sm.Chain(S,24,44,-0.017386+0.537403j,work='k44',procs=2)
ch.orders()
lam,g=pickle.load(open('k44/g24.pkl','rb'))
for ab in g:
    for l in g[ab]: g[ab][l].bind(ch.P[l])
o=ch.o; m=o.m; p=m.p
e1,e2=ring2(4,0.02)
for x in (0.4,):
    i=int(np.argmin(np.abs(m.xs-x))); xx=float(m.xs[i])
    y,yx,yxx=m.derivs(i)
    F1=mode_slots(p,m.lam,xx,y,yx,yxx)
    sets=[(e1,{f:{2:s} for f,s in F1.items()}),(e2,{f:{2:s} for f,s in conj_slots(F1).items()})]
    for (a,b),coef in (((2,0),e1*e1),((1,1),e1*e2),((0,2),e2*e2)):
        src=(2,0) if (a,b)==(0,2) else (a,b)
        for l,sol in g.get(src,{}).items():
            G=second_slots(sol,i)
            if (a,b)==(0,2): G=conj_slots(G)
            sets.append((coef,{f:{l:s} for f,s in G.items()}))
    _,_,bgd=st.background_dict(p.bg,xx)
    pr=residual_of(bgd,xx,sets,o.th,o.Ys,o.P,p.q,o.ls)
    for ab in ((2,0),(1,1)):
        for l in (2,):
            R={k:cauchy2(v,4,ab[0],ab[1],0.02) for k,v in pr[l].items()}
            Sc=o.stack_cache(ab,l)
            print(ab,l,x)
            for k in range(0,56,4):
                r=max(abs(np.fft.fft(v)[k])/len(v) for v in R.values())
                s=max(abs(np.fft.fft(v[i])[k])/len(v[i]) for v in Sc.values())
                print("  k",k,"res %.2e src %.2e"%(r,s))
