import pickle,numpy as np,sys
from dss import DSS
f=sys.argv[1]; out=sys.argv[2]; n,M,N,b,r=pickle.load(open(f,'rb')); S0=DSS(n,M,N,b); w=2*np.arctanh(1/np.sqrt(n+1))
n=float(sys.argv[3]) if len(sys.argv)>3 and ',' not in sys.argv[3] else n
for q in [a for a in sys.argv[3:] if ',' in a]:
    M,N,b=q.split(','); M=int(M);N=int(N);b=float(b); S=DSS(n,M,N,b); p,R=S.regrid(S0,r[0],r[1]); w=2*np.arctanh(1/np.sqrt(n+1))
    r=S.newton(p,R,r[2],maxit=12); S0=S; G,d=S.cone(*r[:3]); F=S.center(r[0],r[2]); c=np.abs(np.fft.fft(np.concatenate([F,-F])))/(2*M)
    print('n',n,M,N,b,'Delta %.9f ok %s res %.1e W/w-1 %+.7f max|g| %.5f maxF %.4f minF %.4f'%(r[2],r[4],r[5][-1],S.area(*r[:3])/w-1,np.abs(G).max(),F.max(),F.min()),'tail %.1e'%c[M-5:M].max(),'rest share %.3f'%((np.abs(G)>0.9)*d).mean() if True else '',flush=True)
    if not r[4]: break
    pickle.dump((n,M,N,b,r[:3]),open(out,'wb'))
