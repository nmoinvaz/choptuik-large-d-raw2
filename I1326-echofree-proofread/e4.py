"""(E4): Im of the integral of the exact rate of delta along the path, against pi((L+E)/2-1/4)+B with the sum to K"""
import sys,time; sys.path.insert(0,sys.path[0]); from outer2 import *
import math
GL=[arb.legendre_p_root(10,i,weight=True) for i in range(10)]
def test(r,q,eta,Mm=12,X=50):
    lam=acb(r*r); L=lam/(2*q); F=rhs(lam,q); Lf=float(L.real.mid()); z=acb(0,eta)/r; one=float(abs(q-1).mid())==0
    om=lambda z:(L*((1+z).log()+1/(1+z)-1) if one else L*((1+q*z).log()-q*(1+z).log())/(1-q)); w=om(z); x=float(w.real.mid()); XX=math.pi*Lf+4*Mm
    cor=[w,acb(w.real)]; t=-x
    while t*1.5<XX: t*=1.5; cor.append(acb(-t))
    cor.append(acb(-XX)); cor+=[acb(-XX,math.pi*L.real*i/6) for i in range(1,7)]; cor[-1]=acb(-XX,arb.pi()*L.real)
    def carry(z,a,b):
        while True:
            d=b-a; m=float(abs(d).mid())
            if m==0: return z
            h=min(m,0.12*max(float(abs(a).mid()),1e-9),1.5); s=d if h==m else d*(arb(h)/arb(m)); z=step(F,z,s); a=a+s
            if h==m: return z
    tot=arb(0); zz=z; cur=w
    for a,b in zip(cor,cor[1:]):
        nodes=sorted([((a+b)/2+(b-a)/2*x,wt) for x,wt in GL],key=lambda t: float(abs(t[0]-a).mid()))
        for p,wt in nodes:
            zz=carry((zz,acb(0)),cur,p)[0]; cur=p; fs=[]
            for sgn in (1,-1):
                way=[p]; y=float(p.imag.mid())*sgn
                d=min(Mm-y,X) if y<Mm else 0
                if d>0: way.append(p+acb(1,sgn)*arb(d))
                if d<X: way.append(acb(p.real+X,way[-1].imag))
                zs=[zz]
                for u,v in zip(way,way[1:]): zs.append(carry((zs[-1],acb(0)),u,v)[0])
                yv=(zs[-1],fh(zs[-1],lam,q,4))
                for u,v in zip(way[::-1],way[::-1][1:]): yv=carry(yv,u,v)
                fs.append(yv[1])
            ze=1+zz; c=1+q*zz; W=lambda f:c*(1+2*ze*f)+ze*ze*f*f; f1,fc=fs
            rate=c*(c-ze*ze*f1*fc)/(W(f1)*W(fc))+c/(lam*zz*zz); tot+=(rate*(b-a)/2*wt).imag
        zz=carry((zz,acb(0)),cur,b)[0]; cur=b
    Lr=L.real; E=1+(Lr+(Lr*Lr+4*Lr).sqrt())/2; pi=arb.pi(); out=[]
    for K in (1,2,3,4):
        B=-w.imag+(1+z).log().imag/2
        for l in range(2,K+1):
            for m,cs in G[l].items():
                p=m+2-2*l
                if p!=0: B-=(ev(cs,q)*z**p/p*lam**(1-l)).imag
        out.append(float((tot-pi*((Lr+E)/2-arb('0.25'))-B).mid()))
    print(f'r={r} q={float(q.real.mid()):.1f} eta={eta}: angle gained {float(tot.mid()):.6f}; (exact - (E4) without O) eta^(2K), K=1..4:',' '.join('%.3g'%(o*eta**(2*(k+1))) for k,o in enumerate(out)))
t=time.time()
for r,q,eta in ((10,acb(1),8),(20,acb(1),8),(20,acb(1),10),(20,acb(1),12),(20,acb(arb('0.5')),10))[int(sys.argv[1]):int(sys.argv[2])]: test(r,q,eta); print('  time',round(time.time()-t,1))
