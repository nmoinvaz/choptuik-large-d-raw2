import numpy as np, time, sys
def dftmat(r, sign=-1):
    k=np.arange(r); W=np.exp(sign*2j*np.pi*np.outer(k,k)/r)
    return np.block([[W.real,-W.imag],[W.imag,W.real]])
def fft_last(Z, radices, sign=-1):
    """Z (B,2,n) float64; returns (B,2,n) DFT along last axis, digit-reversed fixed"""
    B,_,n=Z.shape; cur=Z.reshape(B,2,n); shape_digits=[]
    # recursive: cur shape (B', 2, n') with n' remaining length
    Bc=B; nrem=n
    A=Z.copy()
    A=A.reshape(B,2,n)
    for r in radices:
        m=nrem//r
        # A shape (Bc,2,r*m): view (Bc,2r,m)
        Fb=dftmat(r,sign)
        A=np.matmul(Fb, A.reshape(Bc,2*r,m))      # (Bc,2r,m): [re k1..., im k1...]
        # twiddle W_nrem^{n2*k1}
        k1=np.arange(r)[:,None]; n2=np.arange(m)[None,:]
        w=np.exp(sign*2j*np.pi*k1*n2/nrem); wr=w.real; wi=w.imag
        xr=A[:,:r,:]; xi=A[:,r:,:]
        yr=xr*wr-xi*wi; yi=xr*wi+xi*wr
        A=np.concatenate([yr,yi],axis=1)           # (Bc,2r,m)
        # now treat each (k1) as batch: need (Bc*r,2,m)
        A=A.reshape(Bc,2,r,m).transpose(0,2,1,3).reshape(Bc*r,2,m)
        Bc*=r; nrem=m
    # A shape (B*r1*r2*..., 2, 1)
    A=A.reshape(B,*radices,2)
    perm=[0]+list(range(len(radices),0,-1))+[len(radices)+1]
    A=A.transpose(perm).reshape(B,-1,2).transpose(0,2,1)
    return np.ascontiguousarray(A)
if __name__=="__main__":
    B=int(sys.argv[1]); n=int(sys.argv[2]); rad=[int(v) for v in sys.argv[3].split(",")]
    rng=np.random.default_rng(0); x=rng.standard_normal((B,n))+1j*rng.standard_normal((B,n))
    Z=np.stack([x.real,x.imag],1)
    t=time.time(); Y=fft_last(Z,rad); t1=time.time()-t
    t=time.time(); R=np.fft.fft(x,axis=1); t2=time.time()-t
    got=Y[:,0]+1j*Y[:,1]; print("time",t1,"numpy",t2,"err",np.linalg.norm(got-R)/np.linalg.norm(R))
