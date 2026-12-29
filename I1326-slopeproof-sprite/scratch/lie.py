import sympy as sp, itertools, sys
t,s,sig=sp.symbols('t s sigma')
K=6
p=sp.symbols('p0:%d'%(K+1)); q=sp.symbols('q0:%d'%(K+1))
xt,xs,ep,ec=[sp.Function(n)(t,s,p[0],q[0]) for n in ('xt','xs','ep','ec')]
# on-shell: phi_s = Phi, c_s = Gam
Phi=p[2]/q[0]**2-p[1]*q[1]/q[0]**3
Gam=sig*p[1]**2/q[0]
def Dt(f):
    r=sp.diff(f,t)
    for k in range(K):
        r+=sp.diff(f,p[k])*p[k+1]+sp.diff(f,q[k])*q[k+1]
    return r
def Dtn(f,n):
    for _ in range(n): f=Dt(f)
    return f
# s-derivative of the jets: p_k,s = Dt^k Phi
ps=[Dtn(Phi,k) for k in range(K-1)]; qs=[Dtn(Gam,k) for k in range(K-1)]
def Ds(f):
    r=sp.diff(f,s)
    for k in range(K-1):
        r+=sp.diff(f,p[k])*ps[k]+sp.diff(f,q[k])*qs[k]
    return r
Qp=ep-xt*p[1]-xs*Phi
Qc=ec-xt*q[1]-xs*Gam
L1=Ds(Qp)-(sp.diff(Phi,q[0])*Qc+sp.diff(Phi,p[1])*Dt(Qp)+sp.diff(Phi,q[1])*Dt(Qc)+sp.diff(Phi,p[2])*Dt(Dt(Qp)))
L2=Ds(Qc)-(sp.diff(Gam,q[0])*Qc+sp.diff(Gam,p[1])*Dt(Qp))
res=[]
for L in (L1,L2):
    L=sp.together(sp.expand(L)); num=sp.numer(L)
    num=sp.expand(num)
    poly=sp.Poly(num,*(list(p[1:K])+list(q[1:K])))
    for mon,co in poly.terms():
        co=sp.simplify(co)
        if co!=0: res.append((mon,co))
print(len(res))
import pickle
pickle.dump([(m,str(c)) for m,c in res],open('lie_det.pkl','wb'))
for m,c in res[:200]:
    print(m, c)
