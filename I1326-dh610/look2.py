import sympy as sp, pickle, jets
from jets import *
jets.AEQ[0]=sig*(K(0)**2*A(0)+K(0)*Fj(1)-Fj(0)*K(1))
R1,R2=pickle.load(open('res1.pkl','rb'))
Q=sp.expand(sp.cancel(sp.together(R1-D(2*(e-1)*R2/K(0)))))
print(len(Q.args)); print(sp.factor(Q) if len(Q.args)<60 else Q)
