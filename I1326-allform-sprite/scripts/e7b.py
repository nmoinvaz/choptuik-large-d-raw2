from ev2 import *
import pickle
out=pickle.load(open('~/outallform/scratch/refine_150.pkl','rb'))
import sys
f,nt,args,p,fun=out[int(sys.argv[1])]
base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args; c,c3,c2,pv=p
S=Set(4,150); SA=Set(4,100000)
print(len(S.k),len(SA.k))
tm=tset(I,J,L,st,sl)
def mk(Sx): 
    t=basetarget(Sx,base); u,v,e=basis_vars(Sx,c,c2,pv,c3,k0,xs,vs); return T(u,v,e,tm),t
# note design normalisation (u.max etc.) depends on set -> use thinned set's normalisation by computing on S then evaluating raw
Pthin,t=mk(S)
co=lawson(Pthin,t,30)
print("thin worst",100*abs(Pthin@co-t).max())
# raw eval on all rows with same normalisation: replicate T with S's norms
def Tfix(Sx,ref):
    ur,vr,er=ref; u,v,e=Sx
    um=ur.max(); v0,v1=vr.min(),vr.max(); e1=er.max(); cols=[]
    for i,j,l in tm:
        col=np.ones_like(u)
        if i: col=col*(u/um)*ch(2*u/um-1,[0]*(i-1)+[1])
        if j: col=col*ch(2*(v-v0)/(v1-v0)-1,[0]*j+[1])
        if l: col=col*(e/e1)*ch(2*e/e1-1,[0]*(l-1)+[1])
        cols.append(col)
    return np.array(cols).T
ref=basis_vars(S,c,c2,pv,c3,k0,xs,vs)
PA=Tfix(basis_vars(SA,c,c2,pv,c3,k0,xs,vs),ref); tA=basetarget(SA,base)
r=100*(PA@co-tA); print("all-rows worst",abs(r).max())
for q in sorted(set(SA.kk)):
    m=SA.kk==q; print(q,m.sum(),f"{abs(r[m]).max():.4f}",end=" | ")
