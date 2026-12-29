import numpy as np, sys
sys.argv=[sys.argv[0],'10','10']
exec(open('eig2.py').read().split("n=float(sys.argv[1])")[0])
for n in (10.0,2.0):
  for w,lo in [(5,0),(5,1),(6,1),(6,0),(7,0),(7,1)]:
    out=[]
    for K in (50,100,200,400):
        A=build(n,K,w,lo,qlo=min(lo,2))
        ev=np.linalg.eigvals(A); out.append(ev.real.max())
    print('n',n,'w',w,'lo',lo,'maxRe at K=50,100,200,400:',np.round(out,4))
