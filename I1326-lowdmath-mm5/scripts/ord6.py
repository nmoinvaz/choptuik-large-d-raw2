import sys, io, contextlib, json
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
b = {}
for r in map(json.loads, open("st/p4.jsonl")):
    if r["ok"] and r["M"] >= 65 and float(r["D"]) in (6.3, 6.6, 7): b[float(r["D"])] = "st/" + r["state"]
Q = [b[d] for d in sorted(b)] + ["st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz", "st/t4_D8_M65_N124_1.3_0.0153_n1.npz", "st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz"]
# predict a solved state, D 6.1464, from the others, and compare with the solution itself: how far off the fields are, by piece
z = [("st/" + r["state"]) for r in map(json.loads, open("st/p4.jsonl")) if r["ok"] and r["D"] == "6.1464"][-1]; q = np.load(z); print(z)
s = ch.Pieces("6.1464", 65, str(q["degrees"]), "1.2", str(q["u0"]), "n1", cut="0.7"); y = lc.start(s, z); o = lambda v: np.abs(v[:s.nf].h.reshape(2, 2 * s.K, s.N + 1)).max(1)
for n in (2, 3, 4, 5, 6):
    x = lc.predict(s, Q[:n]); e = o(x - y); print(n, "states: period off", f"{s.period(x) - s.period(y):+.1e}", "Y off by piece", *(f"{e[0][ch.Chain.new(type('c', (), dict(s=s))(), k)].max():.0e}" for k in range(len(s.loc))), "Z", *(f"{e[1][ch.Chain.new(type('c', (), dict(s=s))(), k)].max():.0e}" for k in range(len(s.loc))), "size", f"{o(y)[0].max():.1f} {o(y)[1].max():.1f}", flush=True)
