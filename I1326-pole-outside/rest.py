import pickle,numpy as np
C=pickle.load(open('fig2.pkl','rb')); s=np.sqrt(3)
for k in range(1,7): t,g=C[k].T; u=np.linspace(t[0],t[-1],20001); G=np.interp(u,t,g); print(k,'rest share %.3f'%(np.abs(G)>0.9).mean())
e=np.array([-.948,-.111,.0198,.0026,-.0005]); print('e(k+2)/e(k)',e[2:]/e[:-2]); a=np.linalg.solve([[e[1],e[0]],[e[2],e[1]]],[e[2],e[3]]); print('recursion',a,'predict e6',a@[e[3],e[2]])
for n,e in (('D=6',[1.73,1.20,.65,.33,.17]),('D=7',[5.32,3.68,2.44,1.62,1.08])): e=np.array(e); print(n,'ratios',e[1:]/e[:-1],'Aitken of last three',e[-1]-(e[-1]-e[-2])**2/(e[-1]-2*e[-2]+e[-3]))
