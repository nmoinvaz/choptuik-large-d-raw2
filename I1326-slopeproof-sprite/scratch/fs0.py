"""the first slope a1 of the front growth rate, L = 2 + a1/n + ..., from the solution at D = infinity alone (n = D - 2).

At D = infinity a shift of u = r^2 is an exact symmetry of the equations (it raises the growth by 2), with the time relabeled so that c(0) = 1.  At finite n
only two terms break it: c e (2 Z_u + E Z) in the Y equation and e (Z^2/2 - 2 E_u) in the E equation, e = 1/n.  With psi the left null vector of the
D = infinity operator at L = 2:  a1 = -<psi, r>/<psi, (Y_u, Z_u)>.  The first correction of the background drops out.
--mutate=r1|rE leaves one of the two terms out."""
import sys,os,time,numpy as np, scipy.linalg as sl
A=sys.argv[1:]; sys.argv=sys.argv[:1]; sys.path.insert(0,'~/wslopeproof/solver/inner_conv'); import mode_finite as F
MUT=next((a.split('=')[1] for a in A if a.startswith('--mutate=')),''); opt=dict(a[2:].split('=') for a in A if a.startswith('--'))
KNOWN={1:3.032452167583,2:-0.473,3:-3.663,4:-6.672,5:-9.62}; KNOWN=type("K",(dict,),{"__missing__":lambda s,k:float("nan")})(KNOWN)
def one(k,J,M,s):
    st=F.State(f'~/outslopeproof/in/n{k}.txt',D='inf'); J=min(J,st.J); M=min(M,st.M); bg=st.series(J); L,a=st.L,st.a; N=2*L+1
    mul=lambda p,q: np.convolve(p,q)[L:3*L+1]
    def prod(P,Q):
        R=np.zeros((J+1,N),complex)
        for i in range(J+1):
            for j in range(J+1-i): R[i+j]+=mul(P[i],Q[j])
        return R
    def du(P):                                                  # (1 - v)^2 dP/dv / a
        k_=np.arange(J+1)[:,None]; R=-2*k_*P; R[:-1]+=k_[1:]*P[1:]; R[1:]+=(k_[1:]-1)*P[:-1]; return R/a
    Y,Z,E,c,W,B=(bg[x] for x in ('Y','Z','E','c','W','B'))
    Yu,Zu,Eu=du(Y),du(Z),du(E)
    rE=prod(Z,Z)/2-2*Eu; r1=prod(c,2*Zu+prod(E,Z))
    if MUT=='rE': rE=0*rE
    if MUT=='r1': r1=0*r1
    cr=prod(c,rE); g=np.zeros((J+2,N),complex)
    for q in range(J+1):
        h=-cr[q].copy()
        for i in range(q+1): h+=mul(g[i],E[q-i])
        g[q+1]=(a/2*h+2*q*g[q]-(q-1)*(g[q-1] if q>0 else 0))/(q+1)
    g=g[:J+1]
    R1=r1-prod(g,W); R2=prod(cr,Y)-prod(g,B)
    p=F.Pencil(st,J,M,s); sc=(s**np.arange(J+1))[:,None]; sel=lambda P:(P[:,L+p.mo]*sc).ravel()
    b=np.concatenate([sel(Yu),sel(Zu)]); r=np.concatenate([sel(R1),sel(R2)]); K=F.residual_known(p)
    Q=p.A+2*np.eye(p.n); lu=sl.lu_factor(Q,check_finite=False); psi=np.random.default_rng(1).standard_normal(p.n)+0j
    for _ in range(4): psi=sl.lu_solve(lu,psi,trans=2,check_finite=False); psi/=np.linalg.norm(psi)
    return -np.vdot(psi,r)/np.vdot(psi,b), max(K.values()), np.linalg.norm(psi.conj()@Q), st
for k in map(int,opt.get('k','1,2').split(',')):
    for J,M,s in ((int(opt.get('J',44)),int(opt.get('M',13)),float(opt.get('s',0.6))),):
        t=time.time(); v,kn,rs,st=one(k,J,M,s); print(f'solution {k} (state M {st.M} J {st.J}, block J {J} M {M} s {s}): a1 = {v.real:+.9f} {v.imag:+.1e}i   known {KNOWN[k]:+.6f}   miss {v.real-KNOWN[k]:+.1e}   [known modes {kn:.0e}, left null {rs:.0e}, {time.time()-t:.0f} s]',flush=True)
