import sys, io, contextlib, json
tool = sys.argv[1]; sys.path.insert(0, tool); import numpy as np, log_colloc as lc, log_chain as ch
b = {}
for r in map(json.loads, open("st/p4.jsonl")):
    if r["ok"] and r["M"] >= 65 and float(r["D"]) in (6.3, 6.6, 7): b[float(r["D"])] = "st/" + r["state"]
Q = [b[d] for d in sorted(b)] + ["st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz"]
s = ch.Pieces("6", 65, "28+28+28+28+27+27+37", "1.2", "0.00224", "n1", cut="0.7"); x = lc.predict(s, Q); s.join(x); f, J = s.res(x, True)
with contextlib.redirect_stdout(io.StringIO()): F = s.factors(J, 2 * s.K + 30); d = F.solve(-f)
r, e = (v[:s.nf].h.reshape(2, 2 * s.K, s.N + 1) for v in (f, d)); P = s.period(x); print(tool, "period of the start", P, "residual by piece", *(f"{np.abs(r[:, :, J.new(n)]).max():.0e}" for n in range(len(s.loc))), "step by piece", *(f"{np.abs(e[:, :, J.new(n)]).max():.0e}" for n in range(len(s.loc))), f"change of the period {-d.h[-1] / x.h[-1] * P:.1e}", flush=True)
