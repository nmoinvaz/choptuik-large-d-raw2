import sys
from log_colloc import *
import time
def get(path,N=None):
    q=np.load(path); s=Log(str(q['D']),int(q['M']),N or int(q['N']),str(q['uend']),str(q['u0'])); return s,start(s,path)
if __name__=="__main__":
    prev=None
    for p in sys.argv[1:]:
        s,x=get(p); f,J=s.res(x,True); r=2.0**-np.round(np.log2(np.abs(J.dense()).max(1))); t=time.time(); A=J.dense(); U,sv,Vt=scipy.linalg.svd(A*r[:,None],overwrite_a=True,check_finite=False)
        print(p,s.size+1,'svd %.0f s'%(time.time()-t),'count below 1e-6..1e-16:',[int((sv<10.0**-k).sum()) for k in range(4,17)],'max %.1f'%sv[0]); 
        print('  sv',' '.join('%.0e'%q for q in sv[::-1][:80:4]),flush=True)
        np.savez(p.replace('c12','w12'),sv=sv,V=Vt[-90:],U=U[:,-90:],N=s.N,M=s.M)
        for k in (1,5,10,20,40,60):
            y,z,l,w=s.unpack(DD(Vt[-k])); h=[np.hypot(*y.h[2*j:2*j+2]).max() for j in range(s.K)]; print('   #%d'%k,'sv %.0e'%sv[-k],'peak harmonic Y',2*int(np.argmax(h))+1,'share Y,Z,h,w: %.2f %.2f %.2f %.3f'%tuple(np.linalg.norm(q) for q in (y.h,z.h,l.h,w.h)),'Z by radius',' '.join('%.0e'%q for q in np.abs(z.h).max(0)[::8]))
