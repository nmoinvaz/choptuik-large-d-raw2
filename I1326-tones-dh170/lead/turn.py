"""turning point u_t of the leading curve for each tone: root of G(theta0 + beta u)/G(theta0) = 4 lam' u from c_inf^2/(4 lam')"""
import sys,csv,mpmath as mp
mp.mp.dps=25
L={int(r['solution']):r for r in csv.DictReader(open('~/Worktrees/choptuik-large-d/tones/solver/inner_conv/data/ladder_law_states.csv'))}
def G(t):
    m=mp.e**(-2*t); return 4/mp.pi**2*(1-m)*mp.ellipk(m)**2
for k in map(int,sys.argv[1:]):
    r=L[k]; w=mp.mpf(r['omega']); th=mp.atanh(mp.mpf(r['k'])); b=w*w*G(th)/2; us=th/b; g0=G(th)
    rows=sorted((float(x['growth'])-2,float(x['lam_im'])) for x in csv.DictReader(open(f'lead/lead_{k}.csv')) if float(x['lam_im'])>1e-6 and float(x['growth'])>=1.9)
    st=(rows[-1][0]-rows[-2][0],rows[-1][1]-rows[-2][1])
    ext=[(rows[-1][0]+i*st[0],rows[-1][1]+i*st[1]) for i in (1,2,3)]
    prev=None
    print('solution',k,'tone growth lam   |u_t|/u_s arg(u_t) deg')
    for tag,z in [('first',rows[0]),('mid',rows[len(rows)//2]),('top-1',rows[-2]),('top',rows[-1])]+[(f'top+{i+1}',e) for i,e in enumerate(ext)]:
        lam=mp.mpc(*z); u0=(1/g0)/(4*lam)
        try:
            ut=mp.findroot(lambda u: G(th+b*u)/g0-4*lam*u,u0); s='%.2f %.0f'%(abs(ut/us),mp.arg(ut)*180/mp.pi)
        except Exception as e: s='no root: '+str(e)[:50]
        print('  %-6s %.3f%+.3fi  %s'%(tag,z[0],z[1],s))
