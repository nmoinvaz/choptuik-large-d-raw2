import sys,csv,math,numpy as np
sys.path.insert(0,'solver/proof'); import la
rs=list(csv.DictReader(open("solver/inner_conv/data/ladder_law_states.csv")))
k=np.array([int(r["solution"]) for r in rs],float); w=np.array([float(r["omega"]) for r in rs])
print(k.min(),k.max(),len(k))
w2=w**2
base=1.89506*k+4.1174*np.sqrt(k)+6.9355
print("plain law miss in omega%, k=1..8,20,50,100:",[(int(q),round(100*(math.sqrt(b)/ww-1),4)) for q,b,ww in zip(k,base,w) if q in (1,2,3,4,5,8,20,50,100)])
for M in range(0,9):
    for free in (0,3):
        cols=[k**(1-0.5*m) for m in range(0,3)] if free else []
        P=np.array(cols+[k**(-0.5*m) for m in range(1,M+1)]).T if (free or M) else None
        if P is None or P.shape[1]==0: continue
        y=w2 if free else w2-base
        wt=1/w2
        A=P*wt[:,None] if P.ndim==2 else P
        co=la.lstsq(P*wt[:,None],y*wt,cov=False).x
        pred=P@co+(0 if free else base)
        miss=100*(np.sqrt(pred)/w-1)
        print(M,"free" if free else "fixed",P.shape[1],f"worst omega miss {abs(miss).max():.5f}%  at k={int(k[np.argmax(abs(miss))])}")
