import csv,collections,math
sol=list(csv.DictReader(open('hp/data/solutions_all_D.csv')))
d=collections.defaultdict(dict)
for r in sol:
    if r['best']=='1':
        k=int(r['solution']);D=float(r['D'])
        d[D].setdefault(k,float(r['Delta']))
print("D steps(k->k+1,k>=3) and step*n^1.5")
for D in sorted(d):
    if not 5.5<=D<=13: continue
    s=d[D];n=D-2
    st=[(k,s[k+1]-s[k]) for k in sorted(s) if k+1 in s and k>=3]
    if st: print(D,[(k,round(x,4),round(x*n**1.5,2)) for k,x in st])
