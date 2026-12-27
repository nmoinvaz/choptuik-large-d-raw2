import sys
from log_colloc import *
p,ser=sys.argv[1:3]
q=np.load(p); s=Log(str(q['D']),int(q['M']),int(q['N']),str(q['uend']),str(q['u0'])); x=DD(q['h'],q['l']); y,z,l,w=s.unpack(x); U=s.u.h
am=lambda f: np.hypot(f[::2],f[1::2])
print('ln h harmonics',' '.join('%.1e'%np.hypot(l.h[2*k-1],l.h[2*k]) for k in range(1,s.K,2)))
a,w0,Y,Z=series(ser); aa=float(a); Z=Z.h; Y=Y.h; hm=np.exp(l.h[0])
E=s.fields(y,z,l); Eh=np.abs(np.fft.rfft(E[6].h,axis=0))/s.G; gh=np.abs(np.fft.rfft(E[10].h,axis=0))/s.G
for j in range(0,s.N+1,8):
    u=U[j]*hm; v=u/(u+aa); f=am(np.polynomial.polynomial.polyval(v,Y)); g=am(np.polynomial.polynomial.polyval(v,Z)); Ya,Za=am(y.h[:,j]),am(z.h[:,j]); K=min(len(f),s.K)
    fm=lambda t: '%.1e %.1e %.1e'%(t[8]/t.max(),t[16]/t.max(),t[min(K,24)-1]/t.max())
    print('U %.4f'%U[j],' straight Y (17,33,47)',fm(Ya),' Z',fm(Za),' | fixed u Y',fm(f),' Z',fm(g), '| E %.1e lnc %.1e'%(Eh[20,j]/Eh[:,j].max(),gh[20,j]/max(gh[:,j].max(),1e-300)))
