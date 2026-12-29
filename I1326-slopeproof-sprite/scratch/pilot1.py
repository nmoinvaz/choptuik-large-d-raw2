import sys,numpy as np,scipy.linalg as sl
sys.path.insert(0,'~/wslopeproof/solver/newmath')
sys.argv=sys.argv[:1]
import front_slope as fs
F=fs.F
st=F.State('~/outslopeproof/in/n1.txt',D='inf')
for (J,M,s) in ((44,13,0.6),(60,17,0.6)):
    r=fs.a1_of('~/outslopeproof/in/n1.txt',J,M,s)
    p=F.Pencil(st,J,M,s)
    n=p.n; Q=p.A+2*np.eye(n)
    # b and R as in a1_of: recompute quickly via the function internals is long; use svd instead
    u,sv,vh=np.linalg.svd(Q)
    print(f'J {J} M {M}: n {n}, smallest singular values {sv[-3:]}, largest {sv[0]:.3e}, gap sv[-2]/sv[0] {sv[-2]/sv[0]:.2e}')
    # bordered matrix with border = left/right singular vectors, last row of inverse
    U=u[:,-1:]; V=vh[-1:].conj().T
    B=np.zeros((n+1,n+1),complex); B[:n,:n]=Q; B[:n,n:]=U; B[n:,:n]=V.conj().T
    Bi=np.linalg.inv(B)
    print('   |B^-1| last row (1-norm, 2-norm):',np.abs(Bi[n]).sum(),np.linalg.norm(Bi[n]),' 2-norm of B^-1:',np.linalg.norm(Bi,2), ' a1',r['a1'].real)
