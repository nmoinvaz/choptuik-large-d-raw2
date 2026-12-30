"""cmp2.py BASE P CONE END: f64 and dd runs stopped after END crossings, crossings and steps side by side"""
import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import one_strength as O, gmpy2
kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cone=O.load_cone(A[2]); gmpy2.get_context().precision=O.PREC
a=O.run(A[0],float(A[1]),dict(cfg,dd=0,end=int(A[3])),cone,False)
b=O.run_dd(A[0],gmpy2.mpfr(A[1]),dict(cfg,dd=1,end=int(A[3])),cone,False)
print("f64",a['why'],a['n'],[f"{float(z):.10f}" for z in a['zs']],a['pk'])
print("dd ",b['why'],b['n'],[f"{float(z):.10f}" for z in b['zs']],b['pk'])
