import csv,sys,math,glob
def load(files):
    rows=[]
    for f in files: rows+=list(csv.DictReader(open(f)))
    return rows
def ana(r):
    c=lambda k: complex(float(r['re_'+k]),float(r['im_'+k])) if 're_'+k in r and r['re_'+k] else None
    run=c('run'); out={}
    for k in ['a','b','c','full','flat','h1','h2','h3','h4','h5','m1','mr','cut2','cut4','cut8','cut16','cut32','cut64']:
        v=c(k)
        if v is None: continue
        out[k]=(abs(v)/abs(run)-1, math.degrees(math.atan2(v.imag,v.real)-math.atan2(run.imag,run.real)))
    lam=float(r['lam'])
    for k in ['a','b','c']:
        if c(k+'+') is not None:
            B=(c(k+'+')-c(k+'-'))/(2*lam); out['born_'+k]=(abs(B)/abs(run), math.degrees(math.atan2(B.imag,B.real)-math.atan2(run.imag,run.real)))
    return run,out
if __name__=='__main__':
    for r in load(sys.argv[1:]):
        run,o=ana(r)
        print(f"s{r['solution']} D{r['D']} M{r['M']} p1_run {abs(run):.4e} table {r['p1_table']} free {float(r['free']):.3e} sec {r['seconds']}")
        for k,(a,b) in o.items(): print(f"   {k:8s} size {a:+.3e} angle {b:+.3f}")
