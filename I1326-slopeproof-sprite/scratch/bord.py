import sys,os,time,numpy as np
J,M=int(sys.argv[1]),int(sys.argv[2]); rho=sys.argv[3]
sys.argv=['x','--radius=2.2e-15','--rho='+rho]
sys.path.insert(0,'~/wslopeproof/solver/inner_conv')
import mode_cert as MC
s=MC.Count(os.path.expanduser('~/in361/inf130.json'),J,M,print)
g4=MC.g4; _put=MC._put
n=s.n0; k=1; inc,inr=s.inc,s.inr; w=s.w; l=2+0j; sg=l.real; hat=0.0; rho_=s.r
da,db=2*s.jr+1+l+1j*s.mr*w,2*s.jr+2+l+1j*s.mr*w; a,b=1/da,2*(s.jr+1)/db/s.r; qa,qb=np.abs(1/da),np.abs(1/db)
ain,aout=a[inr][:,None],a[~inr][:,None]; jin,jout=s.jr[inr],s.jr[~inr]; farc=~inc
g=g4(n+k); eta=s.round+g; Am,bB=1/(1+sg),max(1.0,2/(2+sg))
t=time.time()
K0=ain*(s.R0in+s.times_c(s.Cin,jin,b)); F0=np.eye(n)-K0[:,inc]
u,sv,vh=np.linalg.svd(F0); print('svd',sv[-3:],time.time()-t)
Un=u[:,-1:]; V=vh[-1:].conj().T
Bh=np.zeros((n+k,n+k),complex); Bh[:n,:n]=F0; Bh[:n,n:]=Un*50; Bh[n:,:n]=V.conj().T*np.abs(V).sum(0)[:,None]
Xh=np.linalg.inv(Bh); col=np.abs(Xh).sum(0)*(1+1e-10); aB=np.abs(Bh)
N0=-(Xh@Bh); N0[np.arange(n+k),np.arange(n+k)]+=1; nb=np.abs(N0).sum(0)+g*(col@aB+1)
H=Xh[:,:n]@K0[:,farc]; v=np.abs(H)
S=s.left(_put(inr,col[:n]),a,b,1,qa,qb,0.0); dlt=eta*S[0]*1.01
nb[:n]+=dlt[inc]; nu=float(nb.max())*(1+1e-9); print('nu',nu,'col max',col.max(),'|Xh|',np.abs(Xh).sum(0).max())
vs=v.sum(0)+dlt[farc]; reg=vs+(nb@v+nu*dlt[farc])/(1-nu)
So=s.left(np.where(inr,0.0,1.0),a,b,1,qa,qb,0.0); Kc=aout*(s.R0out+s.times_c(s.Cout,jout,b)); zo=np.abs(Kc).sum(0); zo=zo+eta*So[0]*1.01
f,rho=s.n,s.r; XX=(col[:n]/(1-nu))*np.abs(a[inr])*(1+1e-9); XA=max(Am,float(XX.max()))
hm=np.arange(1,M+1,2); env=np.array([float(XX[abs(s.mr[inr])>=m].max()) for m in hm]); lev=env-np.append(env[1:],0.0); land=lambda T,z: float(sum(v_*T(z-m) for v_,m in zip(lev,hm)))
mc=abs(s.mc); wL=(s.Lm+1)*w-hat
Lc,Lh,Lf=land(s.onec,s.Lm),land(s.home,s.Lm),land(s.far,s.M2+1)
cut=np.array([bB*s.far(s.Lm-v_)/wL+bB*s.farj(s.N1-j-1)/(2*s.N1+3+sg) for j,v_ in zip(s.jc,mc)])
into=np.array([s.first(s.Lm-v_)*bB/rho*Lc+rho/2*s.tY(s.Lm-v_)*Lh*bB for v_ in mc])
back=into+np.array([s.first(s.Lm-v_)*bB/rho*f['c']*Am+rho/2*s.tY(s.Lm-v_)*(f['c']*f['W']/rho*bB+f['G'])*Am for v_ in mc])
err=XA*s.defect(bB); total=zo*(1+1e-9)+cut+back+err; total[farc]+=reg*(1+1e-9)
high=bB*f['c']**2/rho/(2*J+3+sg)+rho/2*f['Y']/(J+3)*(bB*f['c']*f['W']/rho+f['G'])/(2*J+5+sg)+err
def beyond(z):
    x=(s.M2+1-z)*w-hat; y=1/(2*x)+(1+max(0.0,-sg))/x**2
    return y*(f['c']**2/rho+f['c']*f['W']*f['Y']/2)+rho/2*f['Y']*f['G']/x+s.far(z)*bB*Am+s.first(z)*bB*f['c']/rho/x+bB*Lf
wide=min(beyond(z) for z in range(4,s.M2-M))+err
near=float(total.max()); at=int(total.argmax())
print(f'near {near:.4f} at {[int(s.jc[at]),int(s.mc[at])]} (zo {zo.max():.3g} reg {reg.max():.3g} cut+back {(cut+back).max():.3g} err {err:.3g}) high {high:.4f} wide {wide:.4f} XA {XA:.3g}')
print('theta',max(near,high,wide),' ||Xh||_col max',col.max(),' bound ||B^-1|| <= ',max(col.max()/(1-nu),1)/(1-max(near,high,wide)))
