import csv,glob,sys,os
D=sys.argv[1]  # prefix like s6_7
for f in sorted(glob.glob(f"{sys.argv[2]}/{D}*.csv")):
    rows=list(csv.DictReader(open(f)))
    real=[float(r["rate"]) for r in rows if abs(float(r["phase"]))<1e-6 and float(r["rate"])>0.02]
    cx=[(float(r["rate"]),float(r["phase"])) for r in rows if 1e-6<float(r["phase"])<3 and float(r["rate"])>0.02]
    print(os.path.basename(f), rows[0]["grid"], " ".join(f"{v:.4f}" for v in real[:14]), "| cx", " ".join(f"{v:.3f}" for v,p in cx[:4]))
