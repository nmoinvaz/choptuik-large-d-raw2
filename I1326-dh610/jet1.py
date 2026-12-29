import sympy as sp, itertools, sys, time
e, s = sp.symbols('e s')
e1 = e/(1-e)
NT, NS = 7, 6
F = {}
def J(name,i,j):
    k=(name,i,j)
    if k not in F: F[k]=sp.Symbol(f"{name}_{i}{j}")
    return F[k]
rev = lambda: {v:k for k,v in F.items()}
def Dt(x):
    x=sp.sympify(x); out=0
    for sym in x.free_symbols:
        if sym in (e,s): continue
        n,i,j=REV[sym]; out+=sp.diff(x,sym)*J(n,i+1,j)
    return out
def Ds(x):
    x=sp.sympify(x); out=sp.diff(x,s)
    for sym in x.free_symbols:
        if sym in (e,s): continue
        n,i,j=REV[sym]; out+=sp.diff(x,sym)*J(n,i,j+1)
    return out
REV={}
def reg(sym):
    pass
def sym(n,i,j):
    v=J(n,i,j); REV[v]=(n,i,j); return v
for n in "phi c rho u a".split():
    for i in range(NT+1):
        for j in range(NS+1): sym(n,i,j)
c=sym('c',0,0); ct=sym('c',1,0)
def Dd(x): return Dt(x)/c
phi_t=sym('phi',1,0); phi_s=sym('phi',0,1); phi_ss=sym('phi',0,2)
kappa=phi_t/c
S=kappa**2+2*e*s*phi_s**2
E=S/2-e*sym('rho',0,0)
# rules: dict sym -> expr (for the base derivative), extended by differentiation
def rule_phi_tt():
    rhs=(1+e)*phi_s+2*e*s*phi_ss+2*e*s*E*phi_s
    return c**2*rhs+phi_t*ct/c
def rule_u_tt():
    us=sym('u',0,1); uss=sym('u',0,2); ut=sym('u',1,0)
    rhs=(1+e)*us+2*e*s*uss+2*e*s*E*us
    return c**2*rhs+ut*ct/c
