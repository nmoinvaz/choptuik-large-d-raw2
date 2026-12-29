from ev2 import *
import pickle,sys,os
S=Set(4,150)
out=pickle.load(open('~/outallform/scratch/refine_150.pkl','rb'))
def run(args,p,I,J,L,target_n=(46,44,42,40,38,36,34,32,30)):
    base,xs,vs,k0,c,c3,c2,pv,*_=args; c,c3,c2,pv=p
    tm=[(i,j,l) for l in range(L+1) for j in range(J+1) for i in range(I+1) if i+l>=1 and i+0.5*j+l<=I+1e-9]
    t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs); P=T(u,v,e,tm)
    cur=list(range(len(tm))); res={}
    # backward elimination on L2 residual norm
    while len(cur)>min(target_n):
        Q=P[:,cur]
        co=np.linalg.lstsq(Q,t,rcond=1e-13)[0]
        # cheap criterion: |coef|*||col||
        sc=abs(co)*np.linalg.norm(Q,axis=0)
        # drop the 3 lowest then refit exactly the worst
        j=int(np.argmin(sc)); cur.pop(j)
        if len(cur) in target_n:
            Q=P[:,cur]; co2=lawson(Q,t,30); r=100*abs(Q@co2-t).max(); res[len(cur)]=(r,[tm[i] for i in cur])
            print(len(cur),f"{r:.4f}",flush=True)
    return res
for idx in (0,1,5):
    f,nt,args,p,fun=out[idx]; print(idx,args,np.round(p,3),"start worst",f)
    run(args,p,9,6,3)
