import sympy as sp
t,S,n=sp.symbols('t s n')
dphi=-(1+S*t)/(sp.sqrt(2)*n); dlr=(t+S)/n; g=sp.simplify(sp.sqrt(2)*dphi/dlr)
print(sp.simplify((sp.diff(g,t)*(1-t**2)/(-dlr)-(1-g**2)*(S+g)).subs(n,S**2-1)))
print('area: int dg/(s+g) -1..1 = ln((s+1)/(s-1)) = 2 arcoth s; w(4,4.5,5,6,7)=',[sp.N(sp.log((sp.sqrt(d-1)+1)/(sp.sqrt(d-1)-1)),5) for d in(4,sp.Rational(9,2),5,6,7)])
# zero of g follows minimum of 2m/r (chi=0) by tau: int_{-1/s}^0 dg/((1-g^2)(s+g))
import mpmath as mp
s=mp.sqrt(3); print('tau from g=-1/s to 0:',mp.quad(lambda g:1/((1-g*g)*(s+g)),[-1/s,0]))
