import sympy as sp
tau,u,h,e=sp.symbols('tau u h e'); e1=e/(1-e)
Y,Z,E,c=[sp.Function(n)(tau,u) for n in 'YZEc']
def F(Y,Z,E,c,uu):
    Q=Y**2+e*uu*Z**2
    F1=Y+2*uu*sp.diff(Y,uu)+sp.diff(Y,tau)-c*(Z+e*(Z+2*uu*sp.diff(Z,uu)+uu*E*Z))
    F2=2*Z+2*uu*sp.diff(Z,uu)+sp.diff(Z,tau)-c*(2*sp.diff(Y,uu)+E*Y)
    F3=E+2*e1*(E+uu*sp.diff(E,uu))-(Q/2+e1*uu*E*(Q/2-E))
    F4=2*sp.diff(c,uu)-c*E
    return [F1,F2,F3,F4]
Fs=F(Y,Z,E,c,u)
sh=lambda f: f.subs(u,u+h*sp.exp(2*tau)) if False else None
# shifted functions: Y(tau, u+h e^{2tau}) built via Subs; use sympy's Function composition
def shifted(f):
    return sp.Function(f.func.__name__)(tau,u+h*sp.exp(2*tau))
Ys,Zs,Es,cs=[shifted(f) for f in (Y,Z,E,c)]
Fsh=F(Ys,Zs,Es,cs,u)
res=[]
for i in range(4):
    d=sp.diff(Fsh[i],h).subs(h,0).doit()
    res.append(d)
# compare with e^{2tau}(d_u F_i + e r_i)
r1=c*(2*sp.diff(Z,u)+E*Z)
rE0=None
# exact E residual: e1*(-2E_u)+(e/2)Z^2+e1*E*(Q/2-E)+e1*e*u*E*Z^2/2, divided by e kept exact
Q=Y**2+e*u*Z**2
rE_exact=-2*e1*sp.diff(E,u)+e/2*Z**2+e1*E*(Q/2-E)+e1*e*u*E*Z**2/2
target=[sp.exp(2*tau)*(sp.diff(Fs[0],u)+e*r1), sp.exp(2*tau)*sp.diff(Fs[1],u), sp.exp(2*tau)*(sp.diff(Fs[2],u)+rE_exact), sp.exp(2*tau)*sp.diff(Fs[3],u)]
for i in range(4):
    print(i+1, sp.simplify(sp.expand(res[i]-target[i])))
