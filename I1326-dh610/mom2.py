import sys
sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import numpy as np, mode_reaction as R
rx=R.RX('/home/nathan/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt',30,33,D="18.058")
e=rx.e; me,mo=rx.me,rx.mo
sc=rx.s**np.arange(rx.Jn)
vec=lambda name,ms:(rx.bg[name][:,rx.L+ms]*sc[:,None]).reshape(-1)
Ev,Zv=vec("E",me),vec("Z",mo)
yz=rx.mm("Y",me,mo)@Zv
lhs=rx.Dop(me,2)@Ev
for nm,rhs in (("1-e+euE",(1-e)*yz+e*rx.mm("uE",me,me)@yz),("1-e",(1-e)*yz),("1",yz),("1+e",(1+e)*yz),("1-e+2euE",(1-e)*yz+2*e*rx.mm("uE",me,me)@yz)):
    d=(lhs-rhs).reshape(rx.Jn,rx.ne); r=rhs.reshape(rx.Jn,rx.ne)
    print(nm,[f"{np.linalg.norm(d[k])/np.linalg.norm(r[k]):.1e}" for k in (0,1,2,3,5,10,20,28)])
print("e",e,"w",rx.w,"L",rx.L,"s",rx.s)
