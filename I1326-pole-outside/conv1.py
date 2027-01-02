import pickle,numpy as np,sys
from dss import DSS
n,M,N,b,r=pickle.load(open('sol1_D4.pkl','rb')); S0=DSS(n,M,N,b)
for M,N,b in ((64,64,0.),(96,48,0.),(96,64,0.),(96,64,2.),(96,80,2.)):
    S=DSS(2,M,N,b); p,R=S.regrid(S0,r[0],r[1]); r=S.newton(p,R,r[2]); S0=S; G,d=S.cone(*r[:3]); w=2*np.arctanh(1/np.sqrt(3)); W=S.area(*r[:3])
    c=np.abs(np.fft.fft(np.concatenate([S.center(r[0],r[2]),-S.center(r[0],r[2])])))/(2*M); print(M,N,b,'Delta %.9f ok %s res %.1e W/w-1 %.6f max|g| %.5f max|F| %.4f'%(r[2],r[4],r[5][-1],W/w-1,np.abs(G).max(),np.abs(S.center(r[0],r[2])).max()),'tail %.1e'%c[M-5:M].max(),flush=True)
pickle.dump((2,M,N,b,r[:3]),open('sol1_D4.pkl','wb'))
