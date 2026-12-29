"""averages of the first two dots against the two stored rules (table of 08:02 UTC): f = 0 the number rule, f = 1 the 1/omega^2 rule"""
import sys; sys.path.insert(0,"~/Source/choptuik-coordinator-kit/n3/gaps"); import glob,json; from blind import low
F={(7,127.92):(1.9822,1.9700),(7,314.917):(2.0472,2.0385),(7,682.33):(2.0728,2.0654),(8,127.92):(1.9542,1.9337),(8,314.917):(2.0301,2.0155),(8,682.33):(2.0610,2.0489),(9,96.5449):(1.8966,1.8604),(9,127.92):(1.9289,1.8992),(9,186.746):(1.9710,1.9459),(9,314.917):(2.0148,1.9941),(9,682.33):(2.0509,2.0340),(10,127.92):(1.9056,1.8655),(10,186.746):(1.9520,1.9183),(10,314.917):(2.0007,1.9738),(10,682.33):(2.0420,2.0204)}
for (k,D),(a,b) in sorted(F.items()):
    for f in glob.glob(f"~/Source/choptuik-coordinator-kit/n3/gaps/sol789/s{k}_D{D:g}_*.json"):
        j=json.load(open(f)); kn=max(float(v) for v in j["known"].values())
        if kn>.02: continue
        p,_,_=low([complex(z[0],z[1]) for z in j["list"]],j["D"]); m=((p[0]+p[1])/2).real; print(f"{k} D {D:7.2f} solved {m:.4f} number {a-m:+.4f} omega {b-m:+.4f} f {(m-a)/(b-a):.2f}")
