import sympy as sp
z,ka,L,h=sp.symbols('z kappa L h'); ze=1+z; lam=2*L/(1+ka); q=1/(1+ka); c=1+q*z
omz=L*z/(ze*(ze+ka)); a1=1/(z*omz); a2=1/(ze*omz); a3=1/((ze+ka)*omz); p=(a1-a2)/2; g=a1*(a1-a3)/4; f=p*h
W=c*(1+2*ze*f)+ze**2*f**2; f_om=c*f/W+c*(1+f)/(lam*z**2)
h_om=(f_om-h*sp.diff(p,z)/omz)/p
D2=h/(1+a1*h+g*h**2)+1+((5*a1-a2)/2-a3)*h
d=sp.together(h_om-D2)
print('(D2) from (E1), every kappa:',sp.simplify(d),' kappa=0:',sp.simplify(d.subs(ka,0)))
print('omega_zeta = lambda z/(2 zeta c):',sp.simplify(omz-lam*z/(2*ze*c)),' p at kappa=0:',sp.factor(p.subs(ka,0)))
rate=sp.diff(D2,h).subs(h,-1)+sp.diff(sp.log(p),z)/omz
s=sp.symbols('s'); A1,A2,A3=sp.symbols('A1 A2 A3')
G=s*A1*(s*A1-s*A3)/4; D=h/(1+s*A1*h+G*h**2)+1+((5*s*A1-s*A2)/2-s*A3)*h
print('rate of delta to first order minus (1+p+2a1):',sp.simplify(sp.series(sp.diff(D,h).subs(h,-1)+s*(A3-2*A1),s,0,2).removeO()-(1+s*(A1-A2)/2+2*s*A1)),' (ln p)_omega-(a3-2a1):',sp.simplify(sp.diff(sp.log(p),z)/omz-(a3-2*a1)))
