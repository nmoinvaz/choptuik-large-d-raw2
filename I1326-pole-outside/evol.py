"""near-critical evolution (D=4) on ingoing null lines (method of Christodoulou, Goldwirth-Piran, Garfinkle), my own code.
A center value is carried in the first entry (r=0)."""
import numpy as np,pickle,time
def aux(r,h):
    # r[0]=0
    I=np.concatenate([[0],np.cumsum((h[1:]+h[:-1])/2*np.diff(r))]); ph=np.empty_like(h); ph[1:]=I[1:]/r[1:]; ph[0]=h[0]
    q=np.zeros_like(h); q[1:]=2*(h[1:]-ph[1:])**2/r[1:]
    g=np.exp(np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2*np.diff(r))]))
    G=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(r))]); gb=np.ones_like(h); gb[1:]=G[1:]/r[1:]; return ph,g,gb
def rhs(g,gb,ph,h,r):
    o=np.zeros_like(h); o[1:]=(g[1:]-gb[1:])*(h[1:]-ph[1:])/(2*r[1:]); return o
def center(r,h):   # quadratic extrapolation from points 1,2,3 to r=0
    a,b,c=r[1:4]; return h[1]*b*c/((a-b)*(a-c))+h[2]*a*c/((b-a)*(b-c))+h[3]*a*b/((c-a)*(c-b))
def step(r,h,du):
    ph,g,gb=aux(r,h); h1=h+du/2*rhs(g,gb,ph,h,r); r1=r-du/4*gb; r1[0]=0
    k=np.concatenate([[True],r1[1:]>0.02*(r[2]-r[1])]); rk,hk=r1[k],h1[k]; hk[0]=center(rk,hk)
    p1,g1,b1=aux(rk,hk); h=h[k]+du*rhs(g1,b1,p1,hk,rk); r=r[k]-du*b1/2; r[0]=0
    k=np.concatenate([[True],r[1:]>0.02*(r1[-1]-r1[-2])*0.2]); r,h=r[k],h[k]; h[0]=center(r,h); return r,h,p1[0]
def run(p,N=300,rmax=1.3,rec=False):
    r=np.linspace(0,rmax,N+1); f=lambda r:p*r**2*np.exp(-((r-0.5)/0.18)**2)*4
    e=1e-6; h=f(r)+r*(f(r+e)-f(r-e))/(2*e); u=0; out=[]
    for it in range(200000):
        ph,g,gb=aux(r,h)
        if (1-gb/g).max()>0.99: return 1,u,out
        if r[-1]<1e-10 or (1-gb/g).max()<0.02: return 0,u,out
        du=0.4*(np.diff(r[1:])/gb[2:]).min(); u+=du
        if rec: out.append((u-du,r,h,ph[0]))
        r,h,_=step(r,h,du)
        if len(r)<N//2+4:
            rn=np.empty(2*len(r)-1); rn[::2]=r; rn[1::2]=(r[1:]+r[:-1])/2; hn=np.interp(rn,r,h)
            i=np.arange(1,len(r)-2)
            for a in range(4):
                pass
            x=rn[2*i+1]; L=0
            for a in range(-1,3):
                w=1.
                for b in range(-1,3):
                    if b!=a: w=w*(x-r[i+b])/(r[i+a]-r[i+b])
                L=L+w*h[i+a]
            hn[2*i+1]=L; r,h=rn,hn
    return 0,u,out
if __name__=='__main__':
    t=time.time(); lo,hi=0.1,3.
    while run(hi)[0]==0: hi*=1.5
    print('first',time.time()-t,flush=True)
    for i in range(34):
        m=(lo+hi)/2; b,u,_=run(m)
        if i%4==0: print(i,m,b,u,time.time()-t,flush=True)
        if b: hi=m
        else: lo=m
    print('p*',lo,hi,'u end',u,time.time()-t,flush=True)
    b,u,out=run(lo,rec=True); pickle.dump((lo,hi,out),open('evol.pkl','wb')); print(len(out),u)
    us=np.array([o[0] for o in out]); pc=np.array([o[3] for o in out])
    i=[k for k in range(1,len(pc)-1) if (pc[k]-pc[k-1])*(pc[k+1]-pc[k])<0]; ue,pe=us[i],pc[i]; keep=[0]
    for k in range(1,len(ue)):
        if abs(pe[k]-pe[keep[-1]])>0.3: keep.append(k)
    ue,pe=ue[keep],pe[keep]; print(np.c_[ue,pe])
    for k in range(len(ue)-2):
        d1,d2=ue[k+1]-ue[k],ue[k+2]-ue[k+1]; q=d2/d1; print('Delta/2',-np.log(q),'u*',ue[k+2]+d2*q/(1-q))
