from ev import *
import warnings; warnings.filterwarnings("ignore")
def fitrun(Dmin,xmax,base,I,J,st,c,pv,c2=0.,cx=0.35,C=15.,a1=7.,n_th=70,Dmax=1e9):
    B=data(Dmin,n_th); k,D,d=B.T; n=D-2; x=k/n
    m=(x<=xmax)&(D<=Dmax); k,D,d,n,x=k[m],D[m],d[m],n[m],x[m]
    d8=np.array([ST[int(q)] for q in k])
    if base=="own": bs=d8
    elif base=="sq": bs=np.sqrt(d8**2+(C*k/n**1.5)**2)
    elif base=="sq1": bs=np.sqrt(d8**2*(1+a1*x)+(C*k/n**1.5)**2)
    t=np.log(d/bs)
    u=x/(x+c); v=(1/k+c2/n)**pv
    tm=terms(I,J,st);P=design(u,v,tm)
    co=np.linalg.lstsq(P,t,rcond=1e-13)[0]; r=100*(P@co-t)
    return len(tm),abs(r).max(),len(k),k,D,r
if __name__=="__main__":
    for Dmin,xmax in ((10,0.5),(10,1.0),(10,5),(6,0.5),(6,1),(6,5),(4,0.5),(4,1.5),(4,1e9)):
        for base in ("own","sq","sq1"):
            best=None
            for c,pv,I,J,st in itertools.product((0.35,0.8,2.),(0.5,1.),((7,5,.5),(7,6,1.),(8,5,1.),(6,5,.5)) and (7,8),(5,6),(0.5,1.)):
                nt,w,N,*_=fitrun(Dmin,xmax,base,I,J,st,c,pv)
                if nt<=36 and (best is None or w<best[0]): best=(w,nt,c,pv,I,J,st,N)
            print(f"Dmin {Dmin} xmax {xmax} {base:4s} best worst {best}")
