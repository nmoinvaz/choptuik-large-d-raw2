"""My own check of Eqs (3),(4),(5),(A1),(B1),(B2) and of |grad r|^2, from the metric, no use of the paper's code.
Warped metric ds^2 = r^2[(dth^2-dch^2)/((n-1)y^2)] + r^2 dOmega_n.  For a metric g2 + r^2 dOmega_n:
R_ab = R2_ab - (n/r) D_a D_b r ; R_sphere = [(n-1)(1-|dr|^2) - r Box r] (times the unit sphere metric)."""
import sympy as sp
th,ch=sp.symbols('theta chi',real=True); n,c=sp.symbols('n c'); 
def ricci(g2,r,X,n):
    gi=g2.inv()
    G=[[[sum(gi[a,d]*(sp.diff(g2[d,b],X[e])+sp.diff(g2[d,e],X[b])-sp.diff(g2[b,e],X[d])) for d in range(2))/2 for e in range(2)] for b in range(2)] for a in range(2)]
    def R2(b,e):
        return sum(sp.diff(G[a][b][e],X[a])-sp.diff(G[a][b][a],X[e])+sum(G[a][a][d]*G[d][b][e]-G[a][e][d]*G[d][b][a] for d in range(2)) for a in range(2))
    DD=lambda a,b: sp.diff(r,X[a],X[b])-sum(G[d][a][b]*sp.diff(r,X[d]) for d in range(2))
    Rab=sp.Matrix(2,2,lambda a,b:R2(a,b)-n/r*DD(a,b))
    box=sum(gi[a,b]*DD(a,b) for a in range(2) for b in range(2))
    dr2=sum(gi[a,b]*sp.diff(r,X[a])*sp.diff(r,X[b]) for a in range(2) for b in range(2))
    return Rab,(n-1)*(1-dr2)-r*box,dr2
X=[th,ch]
# general family with y(chi), y'^2 = V(y)
Y=sp.Function('Y')(ch); y=sp.symbols('y',positive=True); yp=sp.symbols('yp',positive=True)
V=lambda y:y**2/(n+1)-1/(n-1)-c/y**(n-1)
s=sp.sqrt(n+1)
def test(s,V,label,vals):
    # r^n = y^n y' e^{s th}; use explicit substitution y''=V'/2
    Yp=sp.Function('P')(ch)
    lr=sp.log(Y)+sp.log(Yp)/n+s*th/n
    r=sp.exp(lr); g2=sp.diag(r**2/((n-1)*Y**2),-r**2/((n-1)*Y**2))
    phi=-(th+s*sp.log(Yp))/(sp.sqrt(2)*n)
    Rab,Rs,dr2=ricci(g2,r,X,n)
    E=[Rab[a,b]-2*n*sp.diff(phi,X[a])*sp.diff(phi,X[b]) for a,b in((0,0),(0,1),(1,1))]+[Rs]
    out=[]
    Vp=sp.diff(V(y),y)/2
    Vpp=sp.diff(V(y),y,2)/2
    Vppp=sp.diff(V(y),y,3)/2
    rep=[(sp.Derivative(Yp,(ch,3)),None)]
    for e in E:
        e=sp.expand(e.doit())
        # replace derivatives: Y'=P, P'=Vp(Y), P''=Vpp(Y) P
        e=e.subs(sp.Derivative(Yp,(ch,2)),(Vpp*yp)).subs(sp.Derivative(Yp,ch),Vp)
        e=e.subs(sp.Derivative(Y,(ch,2)),Vp).subs(sp.Derivative(Y,ch),yp).subs(Yp,yp).subs(Y,y).subs(th,0)
        out.append([sp.N(e.subs(yp,sp.sqrt(V(y))).subs(v),25) for v in vals])
    print(label); [print('   ',[sp.N(abs(q),3) for q in o]) for o in out]
vals=[{n:2,c:sp.Rational(-1,3),y:sp.Rational(5,2)},{n:3,c:sp.Rational(-2,7),y:sp.Rational(7,2)},{n:5,c:sp.Rational(1,7),y:3},{n:sp.Rational(5,2),c:sp.Rational(1,7),y:4}]
test(sp.sqrt(n+1),V,'family (A1), true s: should vanish',vals)
test(sp.sqrt(n+2),V,'family, s=sqrt(n+2) (control): should not',vals)
# the exact reversal
def rev(s,label):
    r=(sp.cosh(ch)*sp.exp(s*th))**(1/n); g2=sp.diag(r**2/(n-1),-r**2/(n-1)); phi=-(th+s*sp.log(sp.cosh(ch)))/(sp.sqrt(2)*n)
    Rab,Rs,dr2=ricci(g2,r,X,n)
    E=[Rab[a,b]-2*n*sp.diff(phi,X[a])*sp.diff(phi,X[b]) for a,b in((0,0),(0,1),(1,1))]+[Rs]
    print(label,[[sp.N(abs(sp.N(e.subs({n:v,ch:sp.Rational(7,10),th:sp.Rational(1,3)}),30)),3) for e in E] for v in(2,3,5,sp.Rational(5,2))])
    print('  |dr|^2 - (n-1)(s^2-tanh^2)/n^2:',[sp.N((dr2-(n-1)*(n+1-sp.tanh(ch)**2)/n**2).subs({n:v,ch:sp.Rational(7,10),th:sp.Rational(1,3)}),20) for v in (2,3,5)])
rev(sp.sqrt(n+1),'Eq (3)'); rev(sp.sqrt(n+sp.Rational(11,10)),'Eq (3), wrong root (control)')
# ray theta=chi+const, moving with -chi up: g = sqrt2 dphi/dln r
t=sp.symbols('t',real=True); S=sp.symbols('s',positive=True) # t=tanh chi
dphi=-(1+S*t)/(sp.sqrt(2)*n); dlr=(t+S)/n
g=sp.simplify(sp.sqrt(2)*dphi/dlr); print('g =',g)
w2=sp.Rational(1,2)*sp.log((S+1)/(S-1)) # arcoth s = w/2
target=-(t+1/S)/(1+t/S); print('g - (-tanh(chi+w/2)) =',sp.simplify(g-target))
# dg/dtau, tau=-ln r ; d/dchi t = 1-t^2
dg=sp.simplify(sp.diff(g,t)*(1-t**2)/(-dlr)/1); print('dg/dtau - (1-g^2)(s+g)=',sp.simplify(dg-(1-g**2)*(S+g)), ' with tau scaled: dtau = -dln r')
