from ev2 import *
for q in (3,):
    s=BALL[(BALL[:,0]==q)&(BALL[:,1]<=12)]; s=s[np.argsort(s[:,1])]
    print(len(s))
    for a in s: print(f"{a[1]:8.4f} {a[2]:.8f}")
