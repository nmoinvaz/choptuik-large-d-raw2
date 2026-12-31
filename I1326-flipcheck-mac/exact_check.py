"""exact_check.py: the exact solution behind the reversal, checked by the conformal formula for the Ricci tensor (any n = D - 2), independent of reversal.py.
g = r^2 ghat, ghat = (dtheta^2 - dchi^2)/(n - 1) + dOmega_n^2, w = ln r = (ln cosh chi + s theta)/n, phi = -(theta + s ln cosh chi)/(sqrt 2 n)
Ric = Ric^ - n (w_ab - w_a w_b) - (box^ w + n |dw|^2) ghat;  field equations Ric = 2 n dphi dphi"""
import sys, sympy as sp
n,th,c,S2=sp.symbols('n theta chi S2',positive=True); s=sp.sqrt(S2 if len(sys.argv)>1 else n+1); T=sp.tanh(c)
w=(sp.log(sp.cosh(c))+s*th)/n; f=-(th+s*sp.log(sp.cosh(c)))/(sp.sqrt(2)*n); d=lambda u,a:sp.diff(u,a); box=(n-1)*(d(d(w,th),th)-d(d(w,c),c)); g2=(n-1)*(d(w,th)**2-d(w,c)**2); tr=box+n*g2; h={(th,th):1/(n-1),(c,c):-1/(n-1),(th,c):0}
E={'sphere':(n-1)-tr}
for a,b in h: E[f'{a}{b}']=-n*(d(d(w,a),b)-d(w,a)*d(w,b))-tr*h[a,b]-2*n*d(f,a)*d(f,b)
for k,v in E.items(): print(k,sp.simplify(v.rewrite(sp.exp)))
wave=sp.simplify((d(d(f,th),th)-d(d(f,c),c)+n*(d(w,th)*d(f,th)-d(w,c)*d(f,c))).rewrite(sp.exp)); print('wave equation',wave)
kap=sp.simplify(d(f,th)/d(w,th)); print('drift: dphi/dln r along the scaling symmetry =',kap,'; 2 kappa^2 =',sp.simplify(2*kap**2))
p=1/(n+1); r2=sp.simplify(p**2*(n+1)*n); print('uniform collapse: r^2 =',r2,', 2 kappa^2 = r^2/n =',sp.simplify(r2/n),'; equal:',sp.simplify(r2/n-2*kap**2)==0)
