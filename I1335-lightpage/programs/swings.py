#!/usr/bin/env python3
"""swings.py BG ... : does the number of full swings of light around its ring, within half an echo, say how many pairs of rings a solution has?  Gravity is averaged over the half echo
(the mean of rho^-2, which is what the rays' angle feels), the ring of that steady background is found, and its swing over half an echo is measured from short maps, so that full turns are not lost."""
import os, re, sys
R0=os.environ.get('NEWMATH','~/Source/choptuik-large-d/solver/newmath/'); files=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,R0)
import numpy as np, tempfile
import light_movie_pair as Pair, ring_end as E
L=Pair.M.lr; H=Pair.H; ENDS={'1':[3.46268],'2':[3.7412,3.33829],'3':[3.87042,3.50520,3.25372]}
for f in files:
    s,D=re.search(r's(\d)_([\d.]+)_nq',f).groups(); D=float(D); z=dict(np.load(f)); F=z['F'].copy()
    for how in ('inverse square','plain'):
        m=(np.mean(F[2]**-2.0,axis=1)**-0.5) if how=='inverse square' else F[2].mean(1); G=F.copy(); G[2]=m[:,None]; t=tempfile.mktemp('.npz'); np.savez(t,**{**z,'F':G}); b=H.rt_state_class(L)(t); T=b.Delta/2
        x=np.linspace(.05,.95,721); a=b.eval(0.0,x)[0]; v=a/x                         # the angular speed of light at rest in xi; rings sit where the flow balances: scan closed rays of a short map
        found=[]; n=40; zz,Phi,ang,nr=L.newton_scan(b,0.0,T/n,np.linspace(.08,.7,32),np.linspace(-.96,.96,21),nsteps=40,xlim=(b.XLO,1.0),iters=30)
        for j in np.flatnonzero(nr<1e-9):
            P=Phi[:,:,j] if Phi.ndim==3 else Phi; tr=P[0,0]+P[1,1]; q=(zz[0,j],zz[1,j],tr,abs(ang[j])/2/np.pi*n)
            if all(abs(q[0]-o[0])>1e-5 for o in found): found.append(q)
        found.sort(); out=[f"xi {q[0]:.4f} {'swings %.3f'%(np.arccos(q[2]/2)*n/2/np.pi) if abs(q[2])<2 else 'unstable'} turns {q[3]:.3f}" for q in found]; k=sum(D<e for e in ENDS[s])
        print(f"s{s} D {D:.4f} half echo {T:.3f} pairs {k} | {how:14s} | "+('; '.join(out) or 'no ring'),flush=True); os.remove(t)
