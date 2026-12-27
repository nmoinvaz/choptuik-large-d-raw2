import sys, numpy as np
sys.path.insert(0, "/home/sprite/wjoinrev/solver/inner_conv"); a0 = sys.argv; sys.argv = sys.argv[:1]
import far_weighted_block_join as J
import review_block_join as R
from flint import arb, ctx
ctx.prec = 200
def author(a, b, c, d, xf, rest, adag, kz):
    t = J.test(arb(a), arb(adag), arb(b), arb(c), arb(d), xf, rest, lambda s: arb(kz))
    return float(t["margin"]) if t.get("ok") is not None and "margin" in t else 0.0, t
worst = 0; n = 0; mism = []
for lab, *rest_ in [("f", *r[1:]) for r in R.FORECAST]:
    row = ("f", *rest_); l, a, b, c, d, xf, rest = R.consts(row)
    m, t = author(a, b, c, d, xf, rest, R.ADAG, R.KZ2); mine = R.my_test(a, b, c, d, xf, rest, R.ADAG, R.KZ2)
    print(f"forecast {l}: author margin {m:.4f} (Z {float(t.get('Z',9)):.4f} lam {float(t.get('lam',0)):.3f}) mine {mine['margin']:.4f} (Z {mine['Z']:.4f} lam {mine['lam']:.3f})")
for s in R.random_sets(400, 5):
    a, b, c, d, xf, rest, adag, kz = s
    m, t = author(a, b, c, d, xf, rest, adag, kz); mine = R.my_test(a, b, c, d, xf, rest, adag, kz)["margin"]; n += 1
    if m > mine * (1 + 1e-3) + 1e-12: mism.append((s, m, mine))
    if mine > 0 and m > 0: worst = max(worst, abs(m / mine - 1))
print("sets", n, "author margin above mine by >0.1%:", len(mism), "; largest |ratio-1| where both close:", worst)
for s, m, mine in mism[:5]: print(s, m, mine)
cnt=0
for s in R.random_sets(400, 5):
    a, b, c, d, xf, rest, adag, kz = s
    m, t = author(a, b, c, d, xf, rest, adag, kz); mt = R.my_test(a, b, c, d, xf, rest, adag, kz)
    if mt["margin"]>1 and (m < 0.9*mt["margin"]):
        cnt+=1
        if cnt<=4: print("lam mine", mt["lam"], "author lam", float(t.get("lam",0)), "margins", mt["margin"], m, t.get("why"))
print("author lower than mine by >10% and mine closes:", cnt)
