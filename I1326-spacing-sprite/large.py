import csv,collections
rows=list(csv.DictReader(open('solver/cauchy/data/cone_data.csv')))
Dl={}
for r in rows: Dl[(int(r['solution']),float(r['D']))]=float(r['Delta'])
byD=collections.defaultdict(dict)
for (s,D),v in Dl.items(): byD[D][s]=v
print("D n | steps k->k+1 for k>=5, and step*n^1.5")
for D in sorted(byD):
    if D<13: continue
    s=byD[D]; n=D-2
    st=[(k,s[k+1]-s[k]) for k in sorted(s) if k+1 in s and k>=5]
    if len(st)>=2: print(D,round(n,1),[(k,round(x,4),round(x*n**1.5,2)) for k,x in st])
