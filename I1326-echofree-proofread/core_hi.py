"""inner problem: f^eps and the phi_i, by integration from the right (stable direction) in u = v^2/4; own code"""
import pickle, os, sympy as sp
from flint import acb, arb, acb_series, ctx
ctx.prec=420
PG=pickle.load(open(os.path.join(os.path.dirname(__file__),'pg.pkl'),'rb'))
qs,zs=sp.symbols('q z')
def coeffs(txt):
    p=sp.Poly(sp.sympify(txt,locals={'q':qs,'z':zs}),zs); return {m[0]:sp.Poly(c,qs).all_coeffs()[::-1] for m,c in p.terms()}
P={l:coeffs(PG['P'][l]) for l in PG['P']}; G={l:coeffs(PG['G'][l]) for l in PG['G']}
def ev(cs,q): return sum((acb(int(sp.Rational(c).p))/int(sp.Rational(c).q)*q**k for k,c in enumerate(cs)),acb(0))
mid=lambda x: acb(x.real.mid(),x.imag.mid())
def smid(s,J): return acb_series([mid(s[i]) for i in range(J)],J)
def Psi_u(v,f,eps,q):
    """df/du = Psi/omega_v0, u = v^2/4, du = v/2 dv; eps, f numbers or series"""
    ze=1+eps*v; c=1+q*eps*v; W=c*(1+2*ze*f)+ze*ze*f*f
    return ((1+f)/(2*ze*v)+v*f/(2*ze*W))*2/v
# Bulirsch-Stoer with fixed columns
NS=[2,4,6,8,10,12,14,16,18,20,22,24]
def bs(rhs,u,y,H,clean):
    T=[]
    for k,n in enumerate(NS):
        h=H/n; y0=y; y1=clean(y+h*rhs(u,y))
        for i in range(1,n): y0,y1=y1,clean(y0+2*h*rhs(u+i*h,y1))
        s=clean((y0+y1+h*rhs(u+H,y1))/2); T.append([s])
        for j in range(1,k+1):
            r=arb(NS[k])/NS[k-j]; T[k].append(clean(T[k][j-1]+(T[k][j-1]-T[k-1][j-1])/(r*r-1)))
    return T[-1][-1]
def fhat(v,eps,q,K=4):
    z=eps*v; return sum((ev(cs,q)*z**i*v**(-2*l) for l in range(1,K+1) for i,cs in P[l].items()),acb(0))
def fhat_ser(v,q,J,K=4):
    a=[acb(0)]*J
    for l in range(1,K+1):
        for i,cs in P[l].items():
            if i<J: a[i]+=ev(cs,q)*v**i*v**(-2*l)
    return acb_series(a,J)
def path(u,X=60):
    """points from u+X.. back to u: diagonal 1+i until Im = 40 if needed, then horizontal; returned from far to near"""
    pts=[u]; w=u
    while float(w.imag.mid())<16 and float(w.real.mid())<16: w=w+acb(arb(1)/4,arb(1)/4); pts.append(w)
    end=float(w.real.mid())+X
    while float(w.real.mid())<end: w=w+acb(arb(1)/2); pts.append(w)
    return pts[::-1]
def solve(v,eps,q,X=60):
    u=v*v/4; pts=path(u,X); rt=lambda s:(4*s).sqrt()
    f=mid(fhat(rt(pts[0]),eps,q))
    for a,b in zip(pts,pts[1:]): f=bs(lambda s,y: Psi_u(rt(s),y,eps,q),a,f,b-a,mid)
    return f
def solve_ser(v,q,J,X=60):
    ctx.cap=J; e=acb_series([0,1],J); u=v*v/4; pts=path(u,X); rt=lambda s:(4*s).sqrt()
    f=smid(fhat_ser(rt(pts[0]),q,J),J)
    for a,b in zip(pts,pts[1:]): f=bs(lambda s,y: Psi_u(rt(s),y,e,q),a,f,b-a,lambda y: smid(y,J))
    return [f[i] for i in range(J)]
