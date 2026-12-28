import csv,sys,math
def cp(r,k):
    return complex(float(r['re_'+k]),float(r['im_'+k])) if r.get('re_'+k) else None
def an(z,ref): return math.degrees(math.atan2((z/ref).imag,(z/ref).real))
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f)):
        run=cp(r,'run'); n=float(r['D'])-2
        print(f"s{r['solution']} D{r['D']} Mb{r['Mb']} n={n:g} w={float(r['omega']):.3f} m1={float(r['m1']):.3f} p1={abs(run):.4e} (table {r['p1_table']}) free={float(r['free']):.3e} [{r['seconds']}s]")
        for k in ['flat','a','h1','h2','m1','mr','born_a']:
            z=cp(r,k)
            if z is not None: print(f"    {k:5s} |z|/p1={abs(z)/abs(run):.4g}  angle {an(z,run):+.2f}")
        if cp(r,'m1') is not None and cp(r,'mr') is not None:
            z=cp(r,'m1')+cp(r,'mr'); print(f"    m1+mr size {abs(z)/abs(run)-1:+.2e} angle {an(z,run):+.3f}")
        B=cp(r,'born_a') or (cp(r,'a+')-cp(r,'a-'))/(2*float(r['lam'])); print(f"    Born(a) |B|/p1={abs(B)/abs(run):.3f} angle {an(B,run):+.1f}; flat+B size {abs(cp(r,'flat')+B)/abs(run)-1:+.2e}")
