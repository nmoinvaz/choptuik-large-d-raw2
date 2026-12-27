"""a series state on a grid, saved in quad-double: mkstart.py TOOL D M:N:UEND:U0:BEND:CUT FILE OUT"""
import sys; sys.path.insert(0,sys.argv[1]); import log_chain as ch, log_colloc as lc, numpy as np, mpmath as mp
D,spec,path,out=sys.argv[2:]; M,N,ue,u0,bend,cut=(spec.split(":")+["n1","0.4"][spec.count(":")-3:])[:6]; q=ch.Pieces(D,int(M),N,ue,u0,bend,cut=cut,num=lc.qd); X=lc.start(q,path)
if out.endswith("clean.npz"): q.keep=1e-29; X=q.clean(X)
q.whole=X; q.save(out,lc.low(X)); y=X[:q.nf].reshape(4*q.K,q.N+1); top=y.max(); mp.mp.dps=75
print(spec, "last coefficients of the pieces:", " ".join(f"{np.abs((y[:,slice(o,o+k+1)]@lc.qd(lc.cheb(k)[3]).T).h).max(0)[-3:].max()/top:.0e}" for o,k in q.parts_k()), flush=True)
