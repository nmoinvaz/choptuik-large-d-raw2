import pickle,numpy as np
from dss import DSS
from evol import aux
lo,hi,out=pickle.load(open('evol.pkl','rb')); us=np.array([o[0] for o in out]); ust=1.410785; Del=3.44
# ray backwards from near u*
i1=np.searchsorted(us,ust-4e-4); r=1.5*(ust-us[i1]); ray={}
for i in range(i1,0,-1):
    o=out[i]; _,g,gb=aux(o[1],o[2]); ray[i]=(ust-o[0],r); 
    if i>1: r+=(us[i]-us[i-1])*np.interp(r,o[1],gb)/2
T=np.array([ray[i][0] for i in sorted(ray)]); Rr=np.array([ray[i][1] for i in sorted(ray)]); I=np.array(sorted(ray))
S=DSS(2,36,26,0.); t0=-np.log(0.03)
ph=np.zeros((S.M,S.N+1)); R=np.zeros(S.M)
for j in range(S.M):
    Tj=np.exp(-(t0+Del/2*j/S.M)); k=I[np.argmin(abs(T-Tj))]; o=out[k]; R[j]=ray[k][1]/ray[k][0]
    p,_,_=aux(o[1],o[2]); ph[j]=np.interp(S.x*ray[k][1],o[1],p); 
print('R',R)
# shift phase: first harmonic of center field has no sine part
c=(ph[:,0]*np.exp(-1j*S.sg)).sum(); a=np.angle(c)
full=np.concatenate([ph,-ph]); cf=np.fft.fft(full,axis=0); k=np.fft.fftfreq(2*S.M,1/(2*S.M)); full=np.real(np.fft.ifft(cf*np.exp(-1j*k*a)[:,None],axis=0)); ph=full[:S.M]
Rf=np.concatenate([R,R]); cR=np.fft.fft(Rf); Rf=np.real(np.fft.ifft(cR*np.exp(-1j*k*a))); R=Rf[:S.M]
cf=np.fft.fft(np.concatenate([ph,-ph]),axis=0); cf[np.abs(k)>21]=0; ph=np.real(np.fft.ifft(cf,axis=0))[:S.M]
E,ER=S.resid(ph,R,Del); print('seed',np.abs(E).max(),np.abs(ER).max())
from lmfix import lmfree
ph,R,Del,c=lmfree(S,ph,R,Del,15); print('LM',c,Del)
r=S.newton(ph,R,Del,verbose=True,damp=0.3)
S0=S
for M,N in ((44,32),(56,40),(64,48)):
    S=DSS(2,M,N,0.); p,R=S.regrid(S0,r[0],r[1]); r=S.newton(p,R,r[2],verbose=True); S0=S
    G,d=S.cone(*r[:3]); w=2*np.arctanh(1/np.sqrt(3)); W=S.area(*r[:3]); print(M,N,'Delta %.10f W %.8f W/w-1 %.5f max|g| %.5f'%(r[2],W,W/w-1,np.abs(G).max()),'R',r[1].min(),r[1].max())
pickle.dump((2,M,N,0.,r[:3]),open('sol1_D4.pkl','wb'))
