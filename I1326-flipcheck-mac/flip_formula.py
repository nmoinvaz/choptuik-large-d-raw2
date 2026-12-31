"""flip_formula.py: the reversal on the light cone in closed form.  g = sqrt 2 dphi/dln r, u = -ln r inward, n = D - 2, s = sqrt(n + 1):
   g' = (1 - g^2)(s + g),   w = int (1 - g^2) du over one reversal = ln[(s + 1)/(s - 1)] = 2 arcoth sqrt(D - 1)"""
import sys,csv,math,os; A=sys.argv; sys.argv=['x']; R='~/Source/choptuik-large-d/'; sys.path[:0]=[R+'solver/newmath',R+'solver/rt',R+'solver/rt/shoot']
import numpy as np
W=lambda D:math.log((math.sqrt(D-1)+1)/(math.sqrt(D-1)-1))
T={}
for r in csv.DictReader(open('~/Source/choptuik-coordinator-kit/anim/links/turns.csv')): T.setdefault(float(r['D']),{})[int(r['solution'])]=float(r['w'])
for D,k,mu in ((3.8,4,.219485029206),(3.6,4,.230843582755),(6.0,5,.153686607704),(6.6,5,.144955527299),(7.0,5,.140227566277),(7.5,5,.135246871837)): T.setdefault(D,{})[k]=2*math.pi*mu
T.setdefault(3.5,{})[4]=1.4906
for r in csv.DictReader(open(R+'solver/newmath/cone_law_J.csv')):
    if r['D']!='inf' and float(r['D'])>=7: T.setdefault(float(r['D']),{}).setdefault(int(r['solution']),(1-float(r['x']))*float(r['Delta'])/2)
def shape(path):
    import quiet_interval as Q, rt_limit as L
    st=L.load_state(path); c=Q.cone_rt(st); n=st['D']-2; s=math.sqrt(n+1); half=st['Delta']/2; u=-np.asarray(c.u); g=np.asarray(c.V)*math.sqrt(2)
    U=np.concatenate([u-half,u,u+half]); V=np.concatenate([-g,g,-g]); o=np.argsort(U); U,V=U[o],V[o]; j=[i for i in range(len(V)-1) if V[i]<0<=V[i+1]]; z=[U[i]-V[i]*(U[i+1]-U[i])/(V[i+1]-V[i]) for i in j]; z0=min(z,key=lambda t:abs(t-U.mean()))
    gg=np.linspace(-.999999,.999999,400001); du=1/((1-gg**2)*(s+gg)); uu=np.concatenate([[0],np.cumsum((du[1:]+du[:-1])/2*np.diff(gg))]); uu-=np.interp(0,gg,uu)
    f=np.interp(U-z0,uu,gg,left=-1,right=1); m=np.abs(U-z0)<half/2; return st['D'],half,np.abs(V-f)[m].max(),U-z0,V,f
if __name__=='__main__':
    print(' D      formula   w of solutions 2, 3, 4, 5, ... (difference in 1e-4)')
    for D in sorted(T):
        q={k:v for k,v in sorted(T[D].items()) if k>1}
        if q and (D<7.6 or D in (8,10,12,16) or len(q)>3): print(f'{D:7.3f} {W(D):.5f}  '+'  '.join(f'{k}: {v:.5f} ({1e4*(v-W(D)):+.1f})' for k,v in q.items()))
    for p in A[1:]: D,h,e,*_=shape(p); print(os.path.basename(p),'D',D,'half period %.3f, largest difference of the reversal from the closed form %.5f'%(h,e))
