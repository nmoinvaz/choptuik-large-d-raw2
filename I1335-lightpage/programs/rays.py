#!/usr/bin/env python3
"""rays.py SOLUTION STATES BG OUT.json : every light ring of one solution at each stored D, followed over half a period, the rays that leave above the end of their pair, and the
compactness 2 m / r = 1 - 1 / a^2 of the solution itself on (xi, t).  Starts: ring_map_pairs.csv, ring_end_rings.csv, light_rays_higher_rings.csv, then extrapolated along D."""
import csv, glob, json, os, re, subprocess, sys
R0=os.environ.get('NEWMATH','~/Source/choptuik-large-d/solver/newmath/'); LO,HI=map(float,os.environ.get('DRANGE','0,9').split(',')); sol,states,bg,out=sys.argv[1:5]; sys.argv=['x']; sys.path.insert(0,R0)
import numpy as np
import light_movie_pair as Pair, ring_end as E, waves_higher as W
M,H=Pair.M,Pair.H; E.KW['rk4']='960'; L=M.lr; rows=lambda f:list(csv.DictReader(open(R0+f)))
ENDS={'1':[3.46268],'2':[3.7412,3.33829],'3':[3.87042,3.50520,3.25372]}[sol]; NT,NX=24,41
known={}
for q in rows('ring_map_pairs.csv'):
    if q['solution']==sol: known.setdefault(round(float(q['D']),4),[]).append((float(q['turns']),float(q['x']),float(q['y'])))
for q in rows('light_rays_higher_rings.csv'):
    if q['solution']==sol and q['x']: known.setdefault(round(float(q['D']),4),[]).append((float(q['turns']),float(q['x']),float(q['y'])))
if sol=='1':
    for q in rows('ring_end_rings.csv'):
        if q['x'] and q['gauge']=='rt': known.setdefault(round(float(q['D']),4),[]).append((float(q['turns']),float(q['x']),float(q['y'])))
br={}
for q in rows('ring_map_branches.csv'):
    if q['solution']==sol: br.setdefault((q['pair'],q['ray']),[]).append((float(q['D']),float(q['turns'])))
names=[p for p in ('last','second','third') if (p,'fewer turns') in br]
def turns_at(p,r,D):
    a=np.array(sorted(br[p,r])); return float(np.interp(D,a[:,0],a[:,1]))
def meeting(i,p):
    """where the two rings of pair p meet: the mean of their places, a line through the last two stored D below the end"""
    m=[]
    for d,v in sorted(known.items()):
        if d>=ENDS[i]: continue
        q=[[np.array(w[1:]) for w in v if abs(w[0]-turns_at(p,r,d))<0.004*w[0]] for r in ('fewer turns','more turns')]
        if q[0] and q[1]: m.append((d,(q[0][0]+q[1][-1])/2))
    (a,u),(b,w)=m[-2:]; print(f'  {p}: meets at x, y =',u+(w-u)*(ENDS[i]-a)/(b-a),'from D',a,b,flush=True); return u+(w-u)*(ENDS[i]-a)/(b-a)
files=sorted(glob.glob(f'{states}/s{sol}_*.rts'),key=lambda f:float(re.search(r'_(\d\.\d+)\.rts',f)[1])); hist={}; res=[]; files=[f for f in files if LO<=float(re.search(r'_(\d\.\d+)\.rts',f)[1])<=HI]
for f in files:
    D=float(re.search(r'_(\d\.\d+)\.rts',f)[1]); npz=f'{bg}/s{sol}_{D:g}_nq200.npz'
    if not os.path.exists(npz):
        subprocess.run([sys.executable,'-B',R0+'light_rays_higher.py','sample',f,'--out='+bg,'--Nq=200'],check=True,stdout=subprocess.DEVNULL); a=f'{bg}/{os.path.basename(f)[:-4]}_nq200.npz'
        if a!=npz: os.rename(a,npz)
    b=H.rt_state_class(L)(npz); assert abs(b.n+2-D)<2e-4,(b.n+2,D); D=float(b.n+2); one=dict(D=round(D,5),pairs=[])
    for i,p in enumerate(names):
        pair={}
        if D<ENDS[i]:
            for w,r in (('a','fewer turns'),('b','more turns')):
                want=turns_at(p,r,D); h=hist.get((p,r),[]); g=[(x,y) for t,x,y in known.get(round(D,4),[]) if abs(t-want)<0.02*want+0.004]; z=None; far=sorted((abs(d-D),x,y) for d,v in known.items() for t,x,y in v if abs(d-D)<0.02 and abs(t-turns_at(p,r,d))<0.02*want+0.004); far=[(x,y) for _,x,y in far[:3]]
                if len(h)>=2:
                    k=h[-3:]; g+= [tuple(np.polyfit([v[0] for v in k],[v[j] for v in k],len(k)-1)@np.array([D**e for e in range(len(k)-1,-1,-1)]) for j in (1,2))]
                for z0 in g+far:
                    try: q=E.ring_numbers(L,b,np.array(z0,float))
                    except Exception: q=None
                    if q and abs(q[2]-want)<0.02*want+0.004 and (w=='a' or abs(q[0]-pair['a']['z'][0])>1e-6 or abs(q[1]-pair['a']['z'][1])>1e-5): z=q; break
                if z is None: print(f'  s{sol} D {D:.4f} {p} {r}: NOT FOUND, wanted {want:.4f} turns, {len(g)} starts',flush=True); continue
                hist.setdefault((p,r),[]).append((D,z[0],z[1])); xs,an,_=M.integrate(b,[z[0]],[z[1]],b.Delta/2,1,per_half=NT,sub=40); xs,an=xs[:,0],np.abs(an[:,0])/2/np.pi
                print(f'  s{sol} D {D:.4f} {p:6s} {r}: x {z[0]:.5f} turns {z[2]:.4f} (stored {want:.4f}) trace {z[3]:.4g}, comes back within {abs(xs[-1]-xs[0]):.1e}',flush=True)
                pair[w]=dict(z=[z[0],z[1]],x=[round(float(v),4) for v in xs],t=[round(float(v),4) for v in an],s=int(abs(z[3])<2))
            pair={k:{a:c for a,c in v.items() if a!='z'} for k,v in pair.items()} if len(pair)==2 else {}
        else:
            z=meeting(i,p); xs,an,left=M.integrate(b,[z[0]],[z[1]],b.Delta/2,16,per_half=NT,sub=40); n=int(min(left[0],16)*NT)+2; n=min(n,len(xs))
            pair=dict(free=dict(left=round(float(min(left[0],16)),3),x=[round(float(v),4) for v in xs[:n,0]],t=[round(float(abs(v))/2/np.pi,4) for v in an[:n,0]])); print(f'  s{sol} D {D:.4f} {p:6s} gone after {left[0]:.2f} half periods, {pair["free"]["t"][-1]:.2f} turns',flush=True)
        one['pairs'].append(pair)
    try:
        nt=96; sl=W.Slices(f,nt); xi=np.linspace(0.02,1,NX); C=np.zeros((NT,NX)); tg=2*np.pi*np.arange(NT)/NT
        for i,s in enumerate(xi):
            _,a2=sl.direct(float(s)); T=sl.s.sol(float(s))[:nt]; v=1-1/a2; o=np.argsort(T%(2*np.pi)); C[:,i]=np.interp(tg,(T%(2*np.pi))[o],v[o],period=2*np.pi)
        one['c']=[int(round(float(v)*250)) for v in C.ravel()]; one['T']=round(float(sl.D2),5); print(f'  s{sol} D {D:.4f} 2m/r up to {C.max():.3f}, half period {sl.D2:.5f}, shrinks by {np.exp(sl.D2):.2f}',flush=True)
    except Exception as e: print(f'  s{sol} D {D:.4f} no compactness: {type(e).__name__} {str(e)[:90]}',flush=True)
    res.append(one); json.dump(dict(sol=sol,ends=ENDS,nt=NT,nx=NX,at=res),open(out,'w'),separators=(',',':'))
print('done',sol,len(res))
