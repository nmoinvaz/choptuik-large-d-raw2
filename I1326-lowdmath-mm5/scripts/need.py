import sys; sys.path.insert(0, "tool4"); import numpy as np, log_chain as ch, log_colloc as lc
for p in sys.argv[1:]:
    q = np.load(p); s = ch.Pieces(str(q["D"]), int(q["M"]), str(q["degrees"]), str(q["uend"]), str(q["u0"]), str(q["bend"]), cut=str(q["cut"])); y, z, l, w = (v.h for v in s.unpack(lc.DD(q["h"], q["l"]))); K = s.K
    A = max((np.hypot(v[0::2], v[1::2]) / np.abs(v).max() for v in (y, z)), key=lambda a: a[-1].max()); B = np.maximum(*(np.hypot(v[0::2], v[1::2]) / np.abs(v).max() for v in (y, z))); top = B[-1].max(); u = s.u.h.ravel(); S = float(np.log1p(u[-1] / float(s.u0)))
    print(f"D {s.D} M {s.M} period {s.period(lc.DD(q['h'], q['l'])):.4f} u0 {s.u0} top harmonic {top:.1e}")
    for o, k, *_ in s.loc:
        C = B[:, o:o + k + 1].max(1); C = np.maximum.accumulate(C[::-1])[::-1]; need = [2 * int((C > f * top).sum()) - 1 for f in (1, 0.1)]
        print(f"   U {u[o]:.1e} to {u[o + k]:.1e}  s/S {np.log1p(u[o] / float(s.u0)) / S:.2f}  needs {need[0]} ({need[0] / s.M:.2f}), for a tenth of it {need[1]}")
