"""two checks behind GAPS_expert.md. (1) member c=0 of Eq (A1) is the flat homogeneous collapse a~t^(1/(n+1)): then 1-|dr|^2 = H^2 r^2 with
H^2 = -2 (dphi)^2/(n+1), and -1/(phi'-norm) ... ; control c=c* must fail. (2) the sum of the tails sum_J (-1)^J e^(-Jd) exp(-v e^(Jw)) holds the powers of Eq (10)."""
import mpmath as mp
mp.mp.dps=30
def flat(n,c,y):
    n=mp.mpf(n); s=mp.sqrt(n+1); V=lambda y:y**2/(n+1)-1/(n-1)-c/y**(n-1); yp=mp.sqrt(V(y)); ypp=mp.diff(V,y)/2
    # ln r = ln y + ln(y')/n + s theta/n ; phi=-(theta+s ln y')/(sqrt2 n); metric r^2(dth^2-dch^2)/((n-1)y^2)
    lrt=s/n; lrc=yp/y+ypp/(n*yp); pt=-1/(mp.sqrt(2)*n); pc=-s*ypp/yp/(mp.sqrt(2)*n); k=(n-1)*y**2
    dr2=k*(lrt**2-lrc**2); dp2=k*(pt**2-pc**2); return (1-dr2)+2*dp2/(n+1)          # zero for flat homogeneous
for n in (2,3,5): print('n',n,'c=0:',mp.nstr(flat(n,0,mp.mpf(3)),5),' c=c*:',mp.nstr(flat(n,-mp.mpf(2)/((n-1)*(n+1)),mp.mpf(3)),5))
w=2*mp.acoth(mp.sqrt(3)); d=mp.mpf('11.324972345')/2                    # D=4: d = n Delta/4 = h
f=lambda v:mp.nsum(lambda J:(-1)**int(J)*mp.exp(-J*d-v*mp.exp(J*w)),[0,60],method='direct') if False else mp.fsum((-1)**J*mp.exp(-J*d-v*mp.exp(J*w)) for J in range(0,80))
def sing(v,q=12): return mp.fsum(mp.gamma(-(d+1j*mp.pi*(2*j+1))/w)*mp.mpf(v)**((d+1j*mp.pi*(2*j+1))/w) for j in range(-q,q)).real/w
reg=lambda v:mp.fsum((-v)**m/mp.factorial(m)/(1+mp.exp(m*w-d)) for m in range(0,60))     # the smooth part, term by term
for v in (.3,.1,.03): print('v',v,'sum - smooth part',mp.nstr(f(v)-reg(v),10),' powers of Eq (10)',mp.nstr(sing(v),10))
