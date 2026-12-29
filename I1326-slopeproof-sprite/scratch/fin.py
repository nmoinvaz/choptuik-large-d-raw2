import sys,glob,numpy as np,scipy.linalg as sl
sys.argv=sys.argv[:1]; sys.path.insert(0,'~/wslopeproof/solver/inner_conv')
import mode_finite as F
rows=[]
for f in sorted(glob.glob('~/outslopeproof/fin/out/*.txt'),key=lambda x:-float(x.split('_D')[1].split('_')[0])):
    st=F.State(f)
    for (J,M,s) in ((30,13,0.6),(36,17,0.6)):
        p=F.Pencil(st,J,M,s); ev=-sl.eigvals(p.A); k=np.argmin(abs(ev-2)); lam=ev[k]
        e=st.e; pred=2+3.0324521676*e-34.38129953*e**2+525.82923*e**3
        rows.append((st.D,J,M,e,lam.real,lam.imag,(lam.real-2)/e,(pred-2)/e))
        print(f'D {st.D:7.0f} J {J} M {M}: lambda = {lam.real:.10f} {lam.imag:+.1e}i  (lambda-2)/e = {(lam.real-2)/e:.6f}   fit series {(pred-2)/e:.6f}   lambda - series {lam.real-pred:+.2e}',flush=True)
