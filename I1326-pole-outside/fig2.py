"""curves of Fig. 2 read from the vector drawing of the pdf; axes calibrated on the dashed exact curve; then other curves are tried"""
import re,numpy as np,scipy.optimize as so,pickle
P=[]
for l in open('page2.svg'):
    if l.startswith('<path') and len(l)>3000:
        d=re.search(r' d="([^"]*)"',l).group(1); v=np.array([[float(q) for q in m] for m in re.findall(r'[ML] ([-\d.]+) ([-\d.]+)',d)]); P.append(v)
s=np.sqrt(3.)
def tau_of_g(g,s):  # integral of 1/((1-g^2)(s+g)) from 0
    return (-np.log(1-g)/(2*(s+1))+np.log(1+g)/(2*(s-1))-np.log((s+g)/s)/(s*s-1))
gg=np.tanh(np.linspace(-14,14,8001)); 
def exact(t,s=s): 
    th=np.linspace(-9,9,20001); g=np.tanh(th); lg1=-np.log(1-g+1e-300); tt=-( np.log1p(-g) if False else (np.log(2)-th-np.log(np.cosh(th))-0*th) )/(2*(s+1))*1.0
    # ln(1-g)= ln2 - th - ln(2cosh th)+... : 1-tanh = e^-th/cosh, 1+tanh = e^th/cosh
    l1=-th-np.log(np.cosh(th)); l2=th-np.log(np.cosh(th)); tt=-l1/(2*(s+1))+l2/(2*(s-1))-np.log((s+g)/s)/(s*s-1); return np.interp(t,tt,g)
E=P[-1]
f=lambda p:(E[:,1]-(p[2]+p[3]*exact((E[:,0]-p[0])/p[1])))
r=so.least_squares(f,[142.,20.,84.,-50.],x_scale=[1,1,1,1]); p=r.x; print('calibration',p,'rms in g',np.sqrt((r.fun**2).mean())/abs(p[3]),'span of dashed tau',(E[0,0]-p[0])/p[1],(E[-1,0]-p[0])/p[1])
C={}
for k,v in zip((6,5,4,3,2,1),P[:6]): C[k]=np.c_[(v[:,0]-p[0])/p[1],(v[:,1]-p[2])/p[3]]
pickle.dump(C,open('fig2.pkl','wb'))
w=2*np.arctanh(1/s); prev=None
for k in range(1,7):
    t,g=C[k].T; H=t[-1]-t[0]; W=np.trapezoid(1-g*g,t); print('solution',k,'points',len(t),'Delta %.3f'%(2*H),'step %s'%('' if prev is None else '%.3f'%(2*H-prev)),'W/w-1 %+.4f'%(W/w-1),'max|g-exact| %.4f'%np.abs(g-exact(t)).max(),'g ends %.4f %.4f'%(g[0],g[-1])); prev=2*H
print('steps expected by Eq (10):',16*np.arctanh(1/s)/2,' Hayward 2pi/sqrt3',2*np.pi/np.sqrt(3))
# alternatives, each fitted to solution k with a shift
def fit(model,x0,k):
    t,g=C[k].T; r=so.least_squares(lambda q:model(t,*q)-g,x0); return r.x,np.abs(r.fun).max(),np.sqrt((r.fun**2).mean())
M={'exact, shift only':(lambda t,a:exact(t-a),[0.]),
 'cubic with free s':(lambda t,a,S:exact(t-a,1+np.exp(S)),[0.,np.log(.7)]),
 'tanh(k t)':(lambda t,a,b:np.tanh(b*(t-a)),[0.,1.7]),
 'two rates fixed at s-1,s+1 but tanh-like: th(mean)+..':(lambda t,a,b,c:np.tanh(b*(t-a)+c*np.sqrt(1+(t-a)**2)-c),[0.,1.7,.5]),
 'erf':(lambda t,a,b:__import__('scipy.special',fromlist=['erf']).erf(b*(t-a)),[0.,1.5]),
 'quintic (1-g^2)(s+g+c g^2)':None}
def quint(t,a,S,c):
    th=np.linspace(-9,9,6001); g=np.tanh(th); dtdth=1/(S+g+c*g*g); T=np.concatenate([[0],np.cumsum((dtdth[1:]+dtdth[:-1])/2*np.diff(th))]); T-=T[3000]; return np.interp(t-a,T,g)
M['quintic (1-g^2)(s+g+c g^2)']=(quint,[0.,1.73,0.])
for k in (2,3,4,5,6):
    print('solution',k)
    for m,(fn,x0) in M.items():
        try: x,mx,rm=fit(fn,x0,k); x=x.copy(); 
        except Exception as e: print(m,e); continue
        if 'free s' in m: x[1]=1+np.exp(x[1])
        print('   %-52s max %.4f rms %.5f  par'%(m,mx,rm),np.round(x,4))
