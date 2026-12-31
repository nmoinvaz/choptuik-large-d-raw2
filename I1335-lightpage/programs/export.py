#!/usr/bin/env python3
"""export.py RUNS OUT.js : the computed waves and rays as one small table for the page.  For each (D, l), over half a period in 24 steps: where the wave is largest (xi), the angle of
its highs beyond the mean turning, and once: the factor of growth, the turns, and the range of xi where it has more than half of its largest size."""
import csv, glob, json, os, re, sys
import numpy as np
R0='~/Source/choptuik-large-d/solver/newmath/'; runs,out=sys.argv[1:3]; NT=24; waves={}
for f in glob.glob(runs+'/w_*_l*.npz'):
    z=np.load(f); P,xi,t,lam,T,l,D=z['P'],z['xi'],z['t'],complex(z['lam']),float(z['T']),int(z['l']),round(float(z['D']),5); sol=(re.search(r'w_s(\d)_',f) or [0,'1'])[1]
    m=np.abs(P).mean(1); k=m.argmax(); turn=lambda P,lam:(lambda p:np.unwrap(np.angle(np.append(p,p[0])*np.exp(1j*lam.imag*T*np.append(t,2*np.pi)/2/np.pi))))(P[k])
    ph=turn(P,lam)
    if ph[-1]<ph[0]: P,lam=P.conj(),lam.conjugate(); ph=turn(P,lam)
    turns=(ph[-1]-ph[0])/2/np.pi/l; s=len(t)//NT; A=np.abs(P); peak=[]
    for j in range(0,len(t),s):
        i=int(np.clip(A[:,j].argmax(),1,len(xi)-2)); a,b,c=A[i-1:i+2,j]; peak.append(round(float(xi[i]+(xi[1]-xi[0])*0.5*(a-c)/(a-2*b+c)),4))
    lag=(ph[:-1]-ph[0]-2*np.pi*l*turns*t/2/np.pi)[::s]/l; half=xi[m>m.max()/2]
    waves.setdefault((sol,D),{})[l]=dict(f=round(float(np.exp(lam.real*T)),4),t=round(float(turns),5),m=round(float(xi[k]),3),h=[round(float(half[0]),3),round(float(half[-1]),3)],x=peak,g=[round(float(v),4) for v in lag])
full=[2,3,4,6,8,12,16,24,32]; waves={k:v for k,v in waves.items() if all(l in v for l in full)}; sols={}
for s in '123':
    at={}; q=None
    for f in sorted(glob.glob(f'{runs}/rays{s}*.json')):
        q=json.load(open(f)); at.update({a['D']:dict(D=a['D'],T=a['T'],c=a['c'],pairs=a['pairs']) for a in q['at'] if 'c' in a and all(a['pairs'])}); nt,nx=q['nt'],q['nx']
    if len(at)>3: sols[s]=dict(ends=q['ends'],at=[at[d] for d in sorted(at)]); print('solution',s,sorted(at))
for s in {k[0] for k in waves}:          # no wave is drawn outside the D it is solved at
    d=[k[1] for k in waves if k[0]==s]; sols[s]['at']=[a for a in sols[s]['at'] if min(d)-1e-3<=a['D']<=max(d)+1e-3]
js=dict(nt=nt,nx=nx,waves={s:{str(D):{str(l):w for l,w in sorted(v.items())} for (q,D),v in sorted(waves.items()) if q==s} for s in sorted({k[0] for k in waves})},sols=sols)
open(out,'w').write('const DATA='+json.dumps(js,separators=(',',':'))+';\n')
for D,v in sorted(waves.items()): print('wave',D,{l:(w['f'],w['m']) for l,w in sorted(v.items())})
print(os.path.getsize(out)//1024,'KB')
