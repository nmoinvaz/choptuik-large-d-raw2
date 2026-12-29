"""scores the second pull rule (pullrule2.py) on the runs of its test set"""
import sys; sys.path.insert(0,"~/Source/choptuik-coordinator-kit/n3/gaps"); from scaled import R; from pullrule2 import P; import twinrule as T
S={(7,127.92),(8,127.92),(7,314.917),(8,314.917),(7,682.33),(8,682.33)}|{(k,d) for k in(9,10) for d in(96.5449,127.92,186.746,314.917,682.33)}
for r in sorted(R,key=lambda r:(r["k"],r["D"])):
    if any(r["k"]==k and abs(r["D"]-d)<.01 for k,d in S): print(f"{r['k']} D {r['D']:.2f} {r['sz']} h {r['h']:.4f} pull {r['P']:.4f} | rule number {P(r['k'],r['h'],'number')-r['P']:+.4f}, 1/number {P(r['k'],r['h'],'1/number')-r['P']:+.4f}, first rule {T.push(r['h'])-r['P']:+.4f}, none {-r['P']:+.4f} | swing^2 {r['s']:.4f} known {r['known']:.0e}")
