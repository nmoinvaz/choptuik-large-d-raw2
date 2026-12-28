import sys, numpy as np
START="/tmp/START_m9.npz"
sys.argv=['x',START,'inf','24','3','--Jc=44','--Mc=9','--cut=9','--dN=10','--d1=6','--dm=6','--goal=1e-14']
import nk_point as K
from fractions import Fraction
fr=Fraction("41/1024"); s=K.Point(K.arb(0),fr,24,3,lambda *v: None)
s.newton(*s.load(START), 1e-14, 6)
s.defect(s.Ya, s.w, s.st.Eh, True)
o=s.bounds()
mt=s.mt; b0=o['b0']
print('b0 op',b0.op,'d0',b0.d0,'back',b0.back,'n',{k:round(v,3) for k,v in b0.n.items()})
print('XA',o['XA'],'R',o['R'])
import numpy as np
sg=np.arange(0.05,0.9,0.05); xs=np.arange(1.05,1.75,0.05)
for x in xs[:8]:
    b=K.Norms(mt,x=x); print('x',round(x,2),'E',round(b.n['E'],2),'c',round(b.n['c'],3),'op',f"{b.op:.3e}")
for g in sg[:12:2]:
    b=K.Norms(mt,sigma=g); print('sigma',round(g,2),'E',round(b.n['E'],2),'op',f"{b.op:.3e}")
print('cut',o['cut'],'err',o['err'],'high',o['high'],'wide',o['wide'])
print('N1',s.N1,'J',s.J)
q=s.N1+1-s.J
for x in xs:
    b=K.Norms(mt,x=x); print('x',round(x,2),'op',f"{b.op:.3e}",'op*x^-q', f"{b.op*x**-q:.3e}", 'q',q, 'op*x^-(N1+1)', f"{b.op*x**-(s.N1+1):.3e}")
