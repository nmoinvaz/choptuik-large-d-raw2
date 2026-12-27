import sys, io, contextlib, json
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
b = {}
for r in map(json.loads, open("st/p4.jsonl")):
    if r["ok"] and r["M"] >= 65 and float(r["D"]) in (6.1464, 6.3, 6.6, 7): b[float(r["D"])] = "st/" + r["state"]
A = [b[d] for d in sorted(b)] + ["st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz"]
for a in sys.argv[1:]:
    M, spec, ue, cut, use = a.split(":"); Q = A[1:] if use == "old" else A[:int(use)]
    s = ch.Pieces("6", int(M), spec, ue, "0.00224", "n1", cut=cut); x = lc.predict(s, Q); s.join(x); f, J = s.res(x, True)
    with contextlib.redirect_stdout(io.StringIO()): F = s.factors(J, 2 * s.K + 30); d = F.solve(-f)
    r, e = (v[:s.nf].h.reshape(2, 2 * s.K, s.N + 1) for v in (f, d)); P = s.period(x); g = r[:, :, J.new(len(s.loc) - 1)]; T = np.abs(np.concatenate([g[i] @ s.A[-1].h[:, 1:].T for i in (0, 1)])).max(0)
    print(a, f"period {P:.5f} change {-d.h[-1] / x.h[-1] * P:+.1e}; step by piece", *(f"{np.abs(e[:, :, J.new(n)]).max():.0e}" for n in range(len(s.loc))), "| residual", f"{np.abs(r).max():.0e}", "at the cone's piece", f"{np.abs(g).max():.0e}", flush=True)
