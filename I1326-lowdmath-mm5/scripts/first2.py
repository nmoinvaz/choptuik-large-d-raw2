import sys, time, io, contextlib
sys.path.insert(0, "tool4"); import numpy as np, log_colloc as lc, log_chain as ch
Q = "st/t4_D10_M57_N96_1.3_0.0413_n1.npz st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz st/t4_D8_M65_N124_1.3_0.0153_n1.npz st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz".split()
for a in sys.argv[1:]:
    M, spec, ue, cut = a.split(":"); s = ch.Pieces("7.2426", int(M), spec, ue, "0.00886", "n1", cut=cut); x = lc.predict(s, Q); s.join(x); f, J = s.res(x, True); A = s.A[0].h; o = len(A); print(a)
    with contextlib.redirect_stdout(io.StringIO()): F = s.factors(J, 2 * s.K + 30); d = F.solve(-f)
    r, e = (v[:s.nf].h.reshape(2, 2 * s.K, s.N + 1)[:, :, :o] for v in (f, d)); amp = lambda v: np.sqrt(v[0::2] ** 2 + v[1::2] ** 2)
    for name, v in (("residual", r), ("step", e)):
        for i, q in enumerate("YZ"):
            C = np.abs(v[i] @ A.T); m = np.maximum(C[0::2], C[1::2]); print(f"  {name:8s} {q} at harmonics 1 5 13 25 37 45 last:", " ".join(f"{m[k].max():.0e}/{m[k][-3:].max():.0e}" for k in (0, 2, 6, 12, 18, 22, s.K - 1)), "| largest at the center", f"{np.abs(v[i][:, 0]).max():.0e}", "at the last point", f"{np.abs(v[i][:, -1]).max():.0e}")
