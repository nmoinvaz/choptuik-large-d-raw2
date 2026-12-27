import sympy as sp, time
t0=time.time()
U,V=sp.symbols('U V',positive=True); n=sp.symbols('n',positive=True)
a,c,e,R0,F0,H0=sp.symbols('a c e R0 F0 H0')
b=n/(n-1); q=sp.sqrt(2)/2
X=U**a*V**c
r=U/V*(1+e*R0*X); f=2*b*U/V**3*(1+e*F0*X); h=q*sp.log(U*V)+e*H0*X
D=sp.diff
ray=lambda g,w:-n/r*(D(r,w,2)-D(r,w)*D(f,w)/f)
Ruu=ray(r,U); Rvv=ray(r,V)
Ruv=-n*D(r,U,V)/r-D(sp.log(f),U,V)
ang=(n-1)*(1+2*D(r,U)*D(r,V)/f)+2*r*D(r,U,V)/f
box=-2/f*(D(h,U,V)+n/(2*r)*(D(r,U)*D(h,V)+D(r,V)*D(h,U)))
eqs=[Ruu-2*n*D(h,U)**2, Ruv-2*n*D(h,U)*D(h,V), Rvv-2*n*D(h,V)**2, ang, box]
# R_ab = 2n d_a h d_b h for the angular part: R_angle = 0 (h has no angular dependence); box h = 0
res=[]
for E in eqs:
    E0=sp.simplify(E.subs(e,0))
    E1=sp.simplify(sp.diff(E,e).subs(e,0)/X)
    res.append((E0,E1))
    print('bg',E0,'| lin', sp.factor(sp.collect(sp.expand(E1),[R0,F0,H0])), flush=True)
print(time.time()-t0)
import pickle; pickle.dump([r_[1] for r_ in res],open('cov_lin.pkl','wb'))
