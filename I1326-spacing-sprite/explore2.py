import csv,collections,math
P=list(csv.DictReader(open('solver/cauchy/data/plateau.csv')))
byD=collections.defaultdict(dict)
for r in P: byD[float(r['D'])][int(r['solution'])]=r
f=lambda x:float(x) if x!='' else float('nan')
print("D n  k  step*n^1.5  F=dmin_k/dmin_k+1  2lnF/step  rate_a0.1 rate_l0.1 (of k+1)")
for D in sorted(byD):
    s=byD[D];n=D-2
    for k in sorted(s):
        if k+1 in s and k>=3 or (k+1 in s and D<7):
            st=f(s[k+1]['Delta'])-f(s[k]['Delta']); F=f(s[k]['dmin'])/f(s[k+1]['dmin'])
            print(D,k,round(st*n**1.5,2),round(F,3),round(2*math.log(F)/st,3),round(f(s[k+1]['rate_a_0.1']),2),round(f(s[k+1]['rate_l_0.1']),2),round(f(s[k+1]['dmin']),5))
