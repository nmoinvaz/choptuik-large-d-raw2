"""the stored second pull rule (pullrule2.py) at the lower dimensions of solutions 7 to 10; the error of the known rates is printed, no row is dropped"""
import sys; sys.path.insert(0,"~/Source/choptuik-coordinator-kit/n3/gaps"); from scaled import R; from pullrule2 import P
import glob,json
G="~/Source/choptuik-coordinator-kit/n3/gaps/sol789/"
def known(k,D,sz):
    for f in glob.glob(f"{G}s{k}_D{D:g}_*.json"):
        j=json.load(open(f))
        if f"{j['J']}x{j['M']}"==sz: return max(float(v) for v in j["known"].values())
    return float("nan")
for r in sorted(R,key=lambda r:(r["k"],r["D"],r["sz"])):
    if r["k"]>6 and r["D"]<127: print(f"{r['k']} D {r['D']:.2f} {r['sz']} h {r['h']:.4f} pull {r['P']:.4f} | 1/number {P(r['k'],r['h'],'1/number')-r['P']:+.4f}, number {P(r['k'],r['h'],'number')-r['P']:+.4f} | swing^2 {r['h']**2-r['P']:+.4f} known {known(r['k'],r['D'],r['sz']):.0e}")
