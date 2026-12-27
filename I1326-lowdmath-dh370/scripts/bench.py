import numpy as np, multidouble as m, time, inspect
print(inspect.signature(m.dd_solve), inspect.signature(m.dd_matmul), inspect.signature(m.dd_inv), inspect.signature(m.dd_op), inspect.signature(m.DDLu), m.isa())
r=np.random.default_rng(0)
for n in (1000,2000):
    A=r.normal(size=(n,n)); z=np.zeros((n,n)); b=r.normal(size=n)
    t=time.time(); m.dd_matmul(A,z,A,z); t1=time.time(); x=m.dd_solve(A,z,b,np.zeros(n)); t2=time.time(); print(n,'matmul %.2f solve %.2f'%(t1-t,t2-t1))
