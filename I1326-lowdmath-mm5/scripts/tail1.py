import sys
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
Q = "st/t4_D10_M57_N96_1.3_0.0413_n1.npz st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz st/t4_D8_M65_N124_1.3_0.0153_n1.npz st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz".split()
def show(name, s, x):
    y, z, l, w = s.unpack(x); out = []
    for (o, *_), A in zip(s.parts, s.A):
        C = np.abs((y[:, o:o + len(A.h)] @ A.T).h); out.append(" ".join(f"{C[k].max():.0e}/{C[k][-3:].max():.0e}" for k in (0, 10, 30, 47)))
    print(f"{name:34s}", " | ".join(out), flush=True)
u0 = 0.00886
for spec in ("3x28+52", "116"):
    s = ch.Pieces("7.2426", 49, spec, "1.3", str(u0), "n1", cut="0.4")
    print(spec, " largest/last coefficient of harmonic parts 0, 10, 30, 47 in each piece"); show("start from 4 states", s, lc.predict(s, Q))
    for p in Q: q = np.load(p); D = str(q["D"]); t = ch.Pieces(D, 49, spec, "1.3", f"{u0 * 3.387 / 3.387 * 0.054 / 0.054 * float(q['u0']) / u0:.4g}", "n1", cut="0.4"); show("seed " + D, t, lc.start(t, p))
    for a in (Q[2:], Q[1:]): show(f"start from {len(a)} states", s, lc.predict(s, a))
