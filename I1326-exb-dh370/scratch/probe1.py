import sys, time, numpy as np, cvxpy as cp
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/exb/solver/rt")
from cone_core import Cone
from cone_closing import cheb_coef_matrix
import cone_defect as cd
d=np.load("/home/nathan/Source/out-exrig/in/s2_n100_h2.npz")
n=int(d["n"]); C=Cone(4.0,n,float(d["sa"]),float(d["sb"])); n1=C.n1
Cm=cheb_coef_matrix(n); eta=float(cd.ETA); T=float(d["T"]); G=d["X"].shape[0]
def J_at(t):
    j=min(int(t/(T/G)),G-1); r=t-j*T/G
    x=d["X"][j] if abs(r)<1e-12 else C.flow(d["X"][j],r,0.003)
    return C.DN(x)[1]
m=np.arange(n+1); ch=np.cosh(m*eta)
Bc=np.kron(np.eye(2),np.diag(ch)@Cm)      # nodal -> scaled coefficient a_m = cosh(m eta) c_m
Bi=np.linalg.inv(Bc)
def Ja(t): return Bc@J_at(t)@Bi
th=np.linspace(0,2*np.pi,400,endpoint=False)
Phi=np.cosh(np.outer(1,m*eta)+1j*np.outer(th,m))/ch[None]      # (M, n+1): T_m(t_k)/cosh(m eta)
def dual(w,Phi,out_cols):
    M=Phi.shape[0]
    a=cp.Variable(2*(n+1),complex=True)
    cons=[cp.abs(Phi@a[:n+1])<=1, cp.abs(Phi@a[n+1:])<=1]
    pr=cp.Problem(cp.Maximize(cp.real(w@a)),cons)
    pr.solve(solver=cp.CLARABEL)
    return pr.value,a.value
t=float(sys.argv[1])*T
J=Ja(t)
print("J size",J.shape,"|J|_max",np.abs(J).max())
# output points
best=0
for comp in (0,1):
    for i in range(0,400,50):
        w=(Phi[i][None]@J[comp*(n+1):(comp+1)*(n+1)])[0]
        t0=time.time(); v,a=dual(w,Phi,None)
        print(comp,i,round(th[i],3),f"{v:.4e}",f"{time.time()-t0:.2f}s")
