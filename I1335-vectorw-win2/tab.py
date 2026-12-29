import csv,glob,sys
pre=sys.argv[1]
d={}
for f in glob.glob(f"D:/choptuik-vectorw-out/scan/{pre}_*.csv"):
    r=list(csv.DictReader(open(f)))
    r=r[0]; d[(float(r["D"]),int(r["l"]))]=(float(r["re"]),r["converged"])
Ds=sorted({k[0] for k in d}); ls=sorted({k[1] for k in d})
print("l  "+" ".join(f"{x:>8g}" for x in Ds))
for l in ls:
    print(f"{l:<3}"+" ".join((f"{d[(D,l)][0]:+.3f}"+("*" if d[(D,l)][1]=="0" else " ")) if (D,l) in d else " "*7+"-" for D in Ds))
