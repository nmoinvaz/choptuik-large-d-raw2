import json,glob,os,sys
for box in sys.argv[1:]:
    for re_ in (-0.1,1.5):
        R=[json.loads(l) for f in glob.glob(os.path.expanduser(f"~/inmb3/lines/{box}/*.jsonl")) for l in open(f)]; R=[v for v in R if v["re"]==re_]
        col=lambda v:max(v["near"],v["high"],v["wide"])
        t=max(R,key=col); x=max(R,key=lambda v:v["XA"])
        print(box,re_,len(R),"largest col %.4f at Im %.4f"%(col(t),t["l"][1]),"| max X %.3e"%max(v["X"] for v in R),"| max XA %.3e at Im %.4f"%(x["XA"],x["l"][1]),"| max nu %.4f"%max(v["nu"] for v in R),"| max errors %.2e"%max(v["errors"] for v in R),"| max eps %.2e"%max(v["eps"] for v in R),"| max sinv %.2e"%max(v["sinv"] for v in R),"| max out %.3f regular %.3f border %.4f cuts %.4f land %.2e"%tuple(max(v[k] for v in R) for k in ("out","regular","border","cuts","land")),"| trunc %.1e"%max(v["trunc"] for v in R), "| max r %.4f"%max(v["r"] for v in R))
