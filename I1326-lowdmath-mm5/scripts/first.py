import sys, time
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
Q = "st/t4_D10_M57_N96_1.3_0.0413_n1.npz st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz st/t4_D8_M65_N124_1.3_0.0153_n1.npz st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz".split()
for a in sys.argv[1:]:
    M, spec, ue, cut = a.split(":"); s = ch.Pieces("7.2426", int(M), spec, ue, "0.00886", "n1", cut=cut); x = lc.predict(s, Q); s.join(x); f, J = s.res(x, True)
    r = f[:s.nf].reshape(2, 2 * s.K, s.N + 1); sizes = " ".join(f"{np.abs(r.h[:, :, J.new(n)]).max():.0e}" for n in range(len(s.loc))); 
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): F = s.factors(J, 2 * s.K + 30); d = F.solve(-f)
    e = d[:s.nf].h.reshape(2, 2 * s.K, s.N + 1); print(a, "residual by piece", sizes, "| step by piece", " ".join(f"{np.abs(e[:, :, J.new(n)]).max():.1e}" for n in range(len(s.loc))), f"dw {d.h[-1]:+.2e}", "cone residual", f"{f[s.nf:].max():.0e}", flush=True)
