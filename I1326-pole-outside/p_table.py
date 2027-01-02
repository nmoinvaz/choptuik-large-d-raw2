import numpy as np
w=lambda D:2*np.arctanh(1/np.sqrt(D-1))
# D=4: Delta of solutions 1,2 mine; 3-6 read from Fig. 2 (+0.030, the drawing stops one sample short, as it does for 1 and 2); W from Table I
Del={1:3.445452,2:7.696318,3:11.277+.03,4:14.949+.03,5:18.610+.03,6:22.298+.03}; e={1:-19.701,2:-.948,3:-.111,4:.0198,5:.0026,6:-.0005}
pr=None
for k in Del: p=2*Del[k]/4/(w(4)*(1+e[k]/100)); print('D=4 solution',k,'Delta %.3f p=%.3f'%(Del[k],p),'' if pr is None else 'step %.3f'%(p-pr)); pr=p
for D,f in ((5,.905),(6,.996),(7,.995),(10,.97),(20,.91)): print('D',D,'Eq(10) step',16*np.arctanh(1/np.sqrt(D-1))/(D-2),' p step at Eq. (10) =',(D-2)/(4*w(D))*16*np.arctanh(1/np.sqrt(D-1))/(D-2),' at the quoted fraction',2*f)
print('D=6, k=1->2 step of p',4.95075-3.19068,' D=7',5.74340-3.90553,' D=5',4.06858-2.43546)
