import csv,io,json,sys
W="/Users/nathan/Worktrees/choptuik-large-d/merge-farcertrev/solver/inner_conv/data/far_weighted_cert.csv"
raw=open(W,newline="").read(); nl="\r\n" if "\r\n" in raw else "\n"; R=list(csv.reader(io.StringIO(raw))); h=R[0]; print(h, repr(nl))
new={}
for J,c in ((70,"c70_57_70_100.npz"),(90,"c90_73_90_100.npz")):
    for r in json.load(open(f"/tmp/claude-501/n3/fcr/new{J}.json"))["rows"]:
        k=(c,float(r["J0"]),None if r["sigma"] is None else float(r["sigma"]),r["quantity"]); assert k not in new; new[k]=r["bound"]
qi=h.index("quantity"); bi=next(i for i,x in enumerate(h) if "certified" in x or "bound" in x); ci,ji,si=0,h.index("J0"),h.index("sigma")
same=ch=miss=0; used=set()
for r in R[1:]:
    k=(r[ci],float(r[ji]),float(r[si]) if r[si] else None,r[qi])
    if k not in new: miss+=1; continue
    used.add(k)
    if new[k]==r[bi]: same+=1
    else:
        a,b=float(r[bi]),float(new[k]); print(k,r[bi],"->",new[k],f"{b/a-1:+.4%}"); ch+=1; assert k[3].startswith("Kpar_Z2") and b>a; r[bi]=new[k]
print("same",same,"changed",ch,"rows not in the rerun",miss,"rerun rows not in the table",len(set(new)-used))
if "write" in sys.argv:
    b=io.StringIO(); csv.writer(b,lineterminator=nl).writerows(R); open(W,"w",newline="").write(b.getvalue())
