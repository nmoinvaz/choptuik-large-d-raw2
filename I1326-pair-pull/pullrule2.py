"""second pull rule, fixed from solutions 5 and 6 at finite D only (runs read by 08:20 UTC, 29 December 2026):
P_k(h) = P6(h) + t (P6(h) - P5(h)), t = k - 6 (rule "number") or t = (1/6 - 1/k)/(1/5 - 1/6) (rule "1/number")"""
import numpy as np
H5=[.1661,.2140,.2565,.2949,.4374,.5122,.6052,.8224,1.1116]; P5=[.0500,.0530,.0563,.0608,.0760,.0715,.0648,.0358,.0036]
H6=[.1873,.2480,.2856,.3507,.4438,.4958,.5005,.6291,.7701,.8399,.9713,1.0245,1.0654,1.1001]; P6=[.0525,.0590,.0646,.0750,.0838,.0834,.0829,.0698,.0500,.0380,.0215,.0143,.0088,.0043]
def P(k,h,rule):
    a,b=float(np.interp(h,H5,P5)),float(np.interp(h,H6,P6)); t=k-6 if rule=="number" else (1/6-1/k)/(1/5-1/6); return b+t*(b-a)
if __name__=="__main__":
    print("read already, so not a test:")
    for k,h,p in((7,.2938,.0739),(7,.7914,.0499),(8,.3397,.0873),(8,.2999,.0800),(8,.7576,.0590)): print(f"  solution {k} h {h:.4f}: solved pull {p:.4f}; number {P(k,h,'number'):.4f} ({P(k,h,'number')-p:+.4f}); 1/number {P(k,h,'1/number'):.4f} ({P(k,h,'1/number')-p:+.4f})")
    print("| h | "+" | ".join(f"{k}, number | {k}, 1/number" for k in(7,8,9,10))+" |")
    for h in(.35,.45,.55,.65,.75,.85,.95): print(f"| {h} | "+" | ".join(f"{P(k,h,'number'):.4f} | {P(k,h,'1/number'):.4f}" for k in(7,8,9,10))+" |")
