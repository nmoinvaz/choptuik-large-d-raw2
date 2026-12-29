import sys,numpy as np,scipy.linalg as sl
sys.argv=sys.argv[:1]; sys.path.insert(0,'~/wslopeproof/solver/inner_conv'); import mode_finite as F
st=F.State('~/outslopeproof/in/n1.txt',D='inf'); J,M,s=30,9,0.6
bg=st.series(J); L,a=st.L,st.a
k_=np.arange(J+1)[:,None]
def du(P):
    R=-2*k_*P; R[:-1]+=k_[1:]*P[1:]; R[1:]+=(k_[1:]-1)*P[:-1]; return R/a
p=F.Pencil(st,J,M,s); sc=(s**np.arange(J+1))[:,None]; sel=lambda P:(P[:,L+p.mo]*sc).ravel()
Yu,Zu=du(bg['Y']),du(bg['Z'])
b=np.concatenate([sel(Yu),sel(Zu)])
Q=p.A+2*np.eye(p.n)
print('|Q b|/|b|',np.linalg.norm(Q@b)/np.linalg.norm(b))
u,sv,vh=np.linalg.svd(Q); print(sv[-4:], sv[0])
x0=vh[-1].conj(); 
print('overlap b with x0', abs(np.vdot(x0,b))/np.linalg.norm(b))
# time vector
xt=np.concatenate([sel(bg['c']*0+ (bg['W']*0))])
N=2*L+1
mul=lambda p_,q_: np.convolve(p_,q_)[L:3*L+1]
def prod(P,Q_):
    R=np.zeros((J+1,N),complex)
    for i in range(J+1):
        for j in range(J+1-i): R[i+j]+=mul(P[i],Q_[j])
    return R
Y,Z,E,c,W,B=(bg[x] for x in ('Y','Z','E','c','W','B'))
print('E0 vs Y0^2/2', np.abs(E[0]-mul(Y[0],Y[0])/2).max(), 'c_u(0)=E0/2')
ks=np.zeros((J+1,N),complex); ks[0]=E[0]/2
xt=np.concatenate([sel(prod(c,W)),sel(prod(c,B))])
kxt=np.concatenate([sel(prod(ks,prod(c,W))),sel(prod(ks,prod(c,B)))])
print('|Qb - k xt|/|Qb|',np.linalg.norm(Q@b-kxt)/np.linalg.norm(Q@b), '  |Qb + k xt|', np.linalg.norm(Q@b+kxt)/np.linalg.norm(Q@b))
print('--- relabel checks (block J=%d M=%d)'%(J,M))
Wd=prod(c,W); Bd=prod(c,B)
def shiftharm(P,m):  # multiply by exp(2 i m theta): harmonic mu -> mu+2m ; arrays index mu+L
    R=np.zeros_like(P)
    if m>0: R[:,2*m:]=P[:,:-2*m]
    elif m<0: R[:,:2*m]=P[:,-2*m:]
    else: R=P.copy()
    return R
w=st.w
psi=np.random.default_rng(1).standard_normal(p.n)+0j
lu=sl.lu_factor(Q) if False else None
import scipy.linalg as sl
lu=sl.lu_factor(Q)
for _ in range(4): psi=sl.lu_solve(lu,psi,trans=2); psi/=np.linalg.norm(psi)
print('left null residual',np.linalg.norm(psi.conj()@Q))
for m in (0,1,-1,2):
    v=np.concatenate([sel(shiftharm(Wd,m)),sel(shiftharm(Bd,m))])
    lamm=1-2j*m*w   # expect A v = (2 i m w -1) v
    r=np.linalg.norm(p.A@v-(2j*m*w-1)*v)/np.linalg.norm(v)
    print(f'm={m}: |A v-(2imw-1)v|/|v|={r:.2e}   |psi^+ v|/|v| = {abs(np.vdot(psi,v))/np.linalg.norm(v):.2e}')
print('psi^+ b',abs(np.vdot(psi,b))/np.linalg.norm(b))
