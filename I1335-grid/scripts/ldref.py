import numpy as np
def lu_ld(M):
    n=M.shape[0]; LU=np.array(M,dtype=np.clongdouble); piv=np.arange(n)
    for k in range(n-1):
        p=k+int(np.argmax(np.abs(LU[k:,k]))); 
        if p!=k: LU[[k,p]]=LU[[p,k]]; piv[[k,p]]=piv[[p,k]]
        LU[k+1:,k]/=LU[k,k]; LU[k+1:,k+1:]-=np.outer(LU[k+1:,k],LU[k,k+1:])
    return LU,piv
def solve_ld(LUp,b):
    LU,piv=LUp; n=LU.shape[0]; y=np.array(b,dtype=np.clongdouble)[piv]
    for k in range(n): y[k+1:]-=LU[k+1:,k]*y[k]
    for k in range(n-1,-1,-1): y[k]=(y[k]-LU[k,k+1:]@y[k+1:])/LU[k,k]
    return y
def newton_eig(A0,A1,A2,lam,v,u,iters=6,log=print):
    A0,A1,A2=(np.asarray(a,dtype=np.clongdouble) for a in (A0,A1,A2)); lam=np.clongdouble(lam); v=np.asarray(v,dtype=np.clongdouble); u=np.asarray(u,dtype=np.clongdouble)
    v=v/(np.vdot(u,v))
    for it in range(iters):
        Mm=A0+lam*A1+lam*lam*A2; r=Mm@v; Mp=A1+2*lam*A2; LUp=lu_ld(Mm); w=solve_ld(LUp,Mp@v)
        dl=np.vdot(u,v)/np.vdot(u,w); lam_new=lam-dl; v=w/np.vdot(u,w)
        log(f'  newton it {it}: lam {complex(lam_new):.10f}  step {abs(complex(dl)):.2e} |M v| {float(np.linalg.norm(r)):.2e}')
        lam=lam_new
        if abs(complex(dl))<1e-13: break
    return complex(lam),v
