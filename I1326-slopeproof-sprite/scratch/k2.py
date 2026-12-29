import sys,os,time,numpy as np,scipy.linalg as sl
sys.argv=['x','--radius=2.2e-15']
sys.path.insert(0,'~/wslopeproof/solver/inner_conv')
import mode_cert as MC
c=MC.Count(os.path.expanduser('~/in361/inf130.json'),48,25,lambda *a:None)
J,M,rho,w=c.J,c.M,c.r,c.w
H=100; JJ=100
def fmt(F):
    R=np.zeros((JJ+1,2*H+1),complex); h=F.shape[1]//2
    nj=min(JJ+1,F.shape[0]); nh=min(H,h)
    R[:nj,H-nh:H+nh+1]=F[:nj,h-nh:h+nh+1]; return R
Y,Cc,G,Z=(fmt(c.f[k]) for k in ('Y','c','G','Z'))
def mul(P,Q):
    R=np.zeros((JJ+1,2*H+1),complex)
    for i in range(JJ+1):
        if not P[i].any(): continue
        for j in range(JJ+1-i):
            if Q[j].any(): R[i+j]+=np.convolve(P[i],Q[j])[H:3*H+1]
    return R
E=mul(Y,Y)/2
mu=np.arange(-H,H+1)
def ddu(P):     # d/du in scaled basis
    R=np.zeros_like(P); R[:-1]=(np.arange(1,JJ+1)[:,None]*P[1:])/rho; return R
def Iop(P):     # I = 1/2 int_0^u, scaled
    R=np.zeros_like(P); R[1:]=(rho/2)/np.arange(1,JJ+1)[:,None]*P[:-1]; return R
def Aop(P,lam=2.0):
    j=np.arange(JJ+1)[:,None]; return P/(2*j+1+lam+1j*mu[None]*w)
def Bop(P,lam=2.0):
    R=np.zeros_like(P); j=np.arange(JJ)[:,None]; R[:-1]=2*(j+1)/(2*j+2+lam+1j*mu[None]*w)*P[1:]/rho; return R
# check Z = B_0(cY): 
Wf=mul(Cc,Y)
print('Z vs B0(cY):',abs(Bop(Wf,0.0)[:60]-Z[:60]).max(), ' G vs cZ:',abs(mul(Cc,Z)[:60]-G[:60]).max())
# block vectors
idx=[(j,m) for j in range(J+1) for m in range(-M,M+1) if m%2!=0]
jj=np.array([a for a,b in idx]); mm=np.array([b for a,b in idx])
vec=lambda P:P[jj,mm+H]
# K from Count
l=2+0j
jr,mr=c.jr,c.mr
da=2*jr+1+l+1j*mr*w; db=2*jr+2+l+1j*mr*w; a=1/da; b=2*(jr+1)/db/c.r
inr,inc=c.inr,c.inc
ain=a[inr][:,None]; jin=jr[inr]
K0=ain*(c.R0in+c.times_c(c.Cin,jin,b)); bm=b*(-1/db); K1=-ain*K0+ain*c.times_c(c.Cin,jin,bm)
K=K0[:,inc]; Kl=K1[:,inc]; n=K.shape[0]
F0=np.eye(n)-K
u,sv,vh=np.linalg.svd(F0); print('smallest sv',sv[-3:])
# h0 = Yu - eta G
ks=mul(Y,Y)[0:1]/2/2   # c_u(0)=E(0)/2, E=Y^2/2 -> power 0 only
eta=np.zeros_like(Y); eta[0]=ks[0]/(1+1j*mu*w)
etaG=np.zeros_like(Y)
for j in range(JJ+1): etaG[j]=np.convolve(eta[0],G[j])[H:3*H+1]
h0=ddu(Y)-etaG
v0=vec(h0)
print('|F0 h0|/|h0| =',np.linalg.norm(F0@v0)/np.linalg.norm(v0), ' |h0|',np.linalg.norm(v0), ' overlap with svd null',abs(np.vdot(vh[-1].conj(),v0))/np.linalg.norm(v0))
# also without eta
print('without gauge term |F0 Yu|/|Yu| =',np.linalg.norm(F0@vec(ddu(Y)))/np.linalg.norm(vec(ddu(Y))))
# residual vector
Zu=ddu(Z); Eu=ddu(E)
r1=mul(Cc,2*Zu+mul(E,Z))
rE=mul(Z,Z)/2-2*Eu
crE=mul(Cc,rE)
g=np.zeros_like(Y)
for q in range(JJ):
    gE=sum(np.convolve(g[i],E[q-i])[H:3*H+1] for i in range(q+1))
    g[q+1]=(rho/(2*(q+1)))*(gE-crE[q])
rt=Aop(r1-mul(g,Z)-mul(Cc,Bop(mul(Y,g))))
vr=vec(rt)
l0=u[:,-1]   # left singular vector (F0^H l0 ~ sv v) -> left null functional: l0^H F0 ~ 0
a1=np.vdot(l0,vr)/np.vdot(l0,Kl@v0)
print('K-form a1 =',a1, ' (target 3.032452167583)')
