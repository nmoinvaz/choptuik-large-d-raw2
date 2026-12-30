"""Step 2 of Appendix E: f_c, f_1 against f^_K on the path zeta_0 -> negative axis -> omega_t; own code. q=1 is D=infinity"""
import sys,time; sys.path.insert(0,sys.path[0]); from core import *
import math
class Pair(tuple):
    pass
def rhs(lam,q):
    def F(y):
        z,f=y; ze=1+z; c=1+q*z; W=c*(1+2*ze*f)+ze*ze*f*f
        return (2*ze*c/(lam*z), c*f/W+c*(1+f)/(lam*z*z))
    return F
def step(F,y,H):
    add=lambda a,b,h: tuple(mid(p+h*r) for p,r in zip(a,b)); T=[]
    for k,n in enumerate(NS):
        h=H/n; y0=y; y1=add(y,F(y),h)
        for i in range(1,n): y0,y1=y1,add(y0,F(y1),2*h)
        g=F(y1); T.append([tuple(mid((a+b+h*r)/2) for a,b,r in zip(y0,y1,g))])
        for j in range(1,k+1):
            r=arb(NS[k])/NS[k-j]; T[k].append(tuple(mid(a+(a-b)/(r*r-1)) for a,b in zip(T[k][j-1],T[k-1][j-1])))
    return T[-1][-1]
def fh(z,lam,q,K): return sum((ev(cs,q)*z**i*z**(-2*l)*lam**(-l) for l in range(1,K+1) for i,cs in P[l].items()),acb(0))
fl=lambda x: complex(float(x.real.mid()),float(x.imag.mid()))
def run(r,q,eta=9.0,Mm=12,X=60):
    lam=acb(r*r); L=lam/(2*q); F=rhs(lam,q); Lf=float(L.real.mid()); z=acb(0,eta)/r
    om=lambda z:(L*((1+z).log()+1/(1+z)-1) if float(abs(q-1).mid())==0 else L*((1+q*z).log()-q*(1+z).log())/(1-q))
    w=om(z); pts=[w,acb(w.real)]; x=float(w.real.mid()); XX=math.pi*Lf+4*Mm
    k=14; pts+=[acb(x-(XX+x)*(i/k)**2) for i in range(1,k+1)]; pts+=[acb(-XX,math.pi*Lf*i/6) for i in range(1,7)]
    out=[]; zz=z; cur=pts[0]
    def carry(z,a,b,lim):
        """z (and f if given) from a to b; step limited by the distance to the tip"""
        while True:
            d=b-a; m=float(abs(d).mid()); 
            if m==0: return z
            h=min(m,lim*max(float(abs(a).mid()),1e-9),4.0); s=d if h==m else d*(arb(h)/arb(m)); z=step(F,z,s); a=a+s
            if h==m: return z
    for p in pts:
        zz=carry((zz,acb(0)),cur,p,0.12)[0] if p is not cur else zz; cur=p
        res=[]
        for sgn in (1,-1):   # f_1: up and right, f_c: down and right
            way=[p]; y=float(p.imag.mid())*sgn
            if y<Mm: way.append(p+acb(1,sgn)*arb(Mm-y))
            e=way[-1]; way.append(acb(p.real+X,e.imag) if float((e-p).real.mid())<X else e)
            zs=[zz]
            for a,b in zip(way,way[1:]): zs.append(carry((zs[-1],acb(0)),a,b,0.12)[0])
            y=(zs[-1],fh(zs[-1],lam,q,4))
            for a,b in zip(way[::-1],way[::-1][1:]): y=carry(y,a,b,0.12)
            assert float(abs(y[0]-zz).mid())<1e-20,(p.str(5),float(abs(y[0]-zz).mid())); res.append(y[1])
        a=float(abs(p).mid()); c=1+q*zz; W=lambda f:c*(1+2*(1+zz)*f)+((1+zz)*f)**2
        resid=[]
        for K in (1,2,3,4):
            f=fh(zz,lam,q,K); fz=sum((ev(cs,q)*(i-2*l)*zz**(i-2*l-1)*lam**(-l) for l in range(1,K+1) for i,cs in P[l].items()),acb(0))
            R=W(f)*(2*(1+zz)*zz*fz-1-f)-lam*zz*zz*f; resid.append((float(abs(R/c).mid())*a**K,float(abs(c*R/(lam*zz*zz*W(f))).mid())*a**(K+1)))
        out.append((fl(p),fl(zz),float((lam*abs(zz)**2).real.mid())/a,[[float(abs(res[j]-fh(zz,lam,q,K)).mid())*a**(K+1) for K in (1,2,3,4)] for j in (0,1)],resid,float((lam*abs(zz)**2).real.mid())))
    print(f'r={r} q={float(q.real.mid()):.2f} L={Lf:.0f}: points {len(out)}, |omega| {abs(out[0][0]):.1f}..{abs(out[-1][0]):.1f}, zeta_t={1+out[-1][1].real:.4f}{out[-1][1].imag:+.1e}i')
    print('   |zeta| %.3f..%.3f  |c| %.3f..%.3f  lam|z|^2/|omega| %.2f..%.2f'%(min(abs(1+o[1]) for o in out),max(abs(1+o[1]) for o in out),min(abs(1+float(q.real.mid())*o[1]) for o in out),max(abs(1+float(q.real.mid())*o[1]) for o in out),min(o[2] for o in out),max(o[2] for o in out)))
    for nm,i in (('f_1',0),('f_c',1)): print('  ',nm,'|f-f^_K||omega|^(K+1), K=1..4: first point',' '.join('%.2f'%x for x in out[0][3][i]),'| largest on the path',' '.join('%.2f'%max(o[3][i][K] for o in out) for K in range(4)),'| at omega_t',' '.join('%.2f'%x for x in out[-1][3][i]))
    print('   |R_K|/|c| |omega|^K largest',' '.join('%.2f'%max(o[4][K][0] for o in out) for K in range(4)),'| residual per unit omega times |omega|^(K+1)',' '.join('%.2f'%max(o[4][K][1] for o in out) for K in range(4)))
if __name__=='__main__':
    t=time.time()
    for r,q in ((10,acb(1)),(20,acb(1)),(40,acb(1)),(20,acb(arb('0.5')))): run(r,q); print('   time',round(time.time()-t,1))
