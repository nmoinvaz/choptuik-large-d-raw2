import sys,time; sys.path.insert(0,sys.path[0]); from core import *
import math
J=5; t0=time.time(); A=lambda x: float(abs(x).mid())
dirs={'0':acb(1),'pi/4':acb(1,1)/arb(2).sqrt(),'pi/2':acb(0,1)}
for q in (acb(1),acb(arb('0.5'))):
    print('q =',q.real.str(3)); 
    for nm,d in dirs.items():
        for m in (8,12,16):
            v=m*d; ph=solve_ser(v,q,J+1); bnd=' '.join('%.3f'%(A(ph[i])*m**(2-i)) for i in range(J+1))
            row=[]
            for R in (60,120,240):
                for s in (1,-1):
                    e=acb(s)/R; f=solve(v,e,q); S=[acb(0)]
                    for i in range(J+1): S.append(S[-1]+e**i*ph[i])
                    row.append((R*s,[A(f-S[j])*R**j*m**(2-j) for j in (1,2,3,4,5)]))
            print(' arg',nm,'|v|',m,' |phi_i||v|^(2-i):',bnd,' realness on v>0:' if nm=='0' else '', max(abs(float(ph[i].imag.mid())) for i in range(J+1)) if nm=='0' else '')
            for a,b in row: print('    1/eps %5d  |f-S_J||eps|^-J|v|^(2-J), J=1..5: '%a,' '.join('%.3f'%x for x in b))
    print('time',round(time.time()-t0,1))
