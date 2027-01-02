import pickle,numpy as np
lo,hi,out=pickle.load(open('evol.pkl','rb'))
us=np.array([o[0] for o in out]); pc=np.array([o[3] for o in out]); re=np.array([o[1][-1] for o in out])
i=[k for k in range(1,len(pc)-1) if (pc[k]-pc[k-1])*(pc[k+1]-pc[k])<0]
for k in i[:60]: print(k,us[k],pc[k],re[k])
