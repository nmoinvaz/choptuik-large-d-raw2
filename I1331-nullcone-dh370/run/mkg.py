import sys,numpy as np
n=float(sys.argv[1]); A=float(sys.argv[2]); out=sys.argv[3]; K=int(sys.argv[4]) if len(sys.argv)>4 else 4000; L=float(sys.argv[5]) if len(sys.argv)>5 else 3.0
r=np.linspace(0,L,K+1)
with open(out,'w') as f:
    f.write('# n %g\n'%n)
    for x in r: f.write('%.17e %.17e\n'%(x,A*np.exp(-x*x)))
