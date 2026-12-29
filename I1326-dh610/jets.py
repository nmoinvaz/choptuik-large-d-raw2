import sympy as sp
e,s=sp.symbols('e s',positive=True)
N=8
a2=2*e/(1-e)
sig=sp.Rational(1,2)
def S_(n,i): return sp.Symbol(f'{n}{i}')
H=sp.Symbol('H')
K=lambda j:S_('k',j); Z=lambda j:S_('z',j); Fj=lambda j:S_('f',j); W=lambda j:S_('w',j); A=lambda j:S_('a',j)
T=lambda j,m:sp.Symbol(f'T{j}_{m}')
Fmom=K(0)*Z(0)*(1-e+2*e*s*H)
Sp=K(0)**2+2*e*s*Z(0)**2
dsH=(Sp/2-(1+a2)*H+a2*s*H*(Sp/2-H))/(a2*s)
# base s-derivatives of the j=0 jets; extra: a-equation and tau
base={}
base[K(0)]=Z(1)-H*K(0)
base[Z(0)]=(K(1)-(1+e)*Z(0)-2*e*s*H*Z(0))/(2*e*s)
base[H]=dsH
base[Fj(0)]=W(1)-H*Fj(0)
base[W(0)]=(Fj(1)-(1+e)*W(0)-2*e*s*H*W(0)-T(0,0))/(2*e*s)
AEQ=[None]
def Dsym(x):
    n=str(x)
    if x==H: return Fmom
    if n[0] in 'kzfwa' and n[1:].isdigit(): return S_(n[0],int(n[1:])+1)
    if n[0]=='T': j,m=n[1:].split('_'); return T(int(j)+1,int(m))
    raise ValueError(n)
def D(x):
    x=sp.sympify(x); out=0
    for v in x.free_symbols:
        if v in (e,s): continue
        out+=sp.diff(x,v)*Dsym(v)
    return out
cache={}
def dsym(x):
    if x in cache: return cache[x]
    n=str(x)
    if x in base: r=base[x]
    elif x==A(0): r=AEQ[0]
    elif n[0]=='T':
        j,m=map(int,n[1:].split('_'))
        r=T(0,m+1) if j==0 else D(dsym(T(j-1,m)))-H*x
    else:
        j=int(n[1:]); r=D(dsym(S_(n[0],j-1)))-H*x
    cache[x]=r; return r
def ds(x):
    x=sp.sympify(x); out=sp.diff(x,s)
    for v in x.free_symbols:
        if v in (e,s): continue
        out+=sp.diff(x,v)*dsym(v)
    return out
