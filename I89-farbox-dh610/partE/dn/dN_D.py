"""float a, a_dag, b_N, c, d_N of the block (J 90, M 29 and 33) from one section, for the fields of one D: dN_D.py FIELDS.pkl M2 OUT.json"""
import sys, time, json
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
pk, M2, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]; sys.argv = sys.argv[:1]
import numpy as np
import far_box_fft as ff, far_weighted_block as fb, far_box_bn as bn
import pickle
class PFields(fb.Fields):
    """fb.Fields at the e of a pilot enclosure (far_box_pilot.py enclose), real e and omega"""
    def __init__(s, res):
        fb.fc.setup(res["N"], res["L"], res["X"], res["SG"]); s.N, s.L, s.X, s.SG = res["N"], res["L"], res["X"], res["SG"]
        r = fb.arb(1) / 25; e = fb.arb(float(res["e"].real)); assert res["e"].imag == 0 and abs(res["omega"].imag) < 1e-12
        e1 = e / (1 - e); s.r, s.e, s.e1, s.omega = r, e, e1, float(res["omega"].real); fc = fb.fc
        c, Y, Z, E, P = (res[k] for k in "cYZEP"); up = lambda f: fc.fx_up(f, r)
        W = fc.fx_mul(c, Y); G = fc.fx_mul(c, Z)
        Y1 = fc.fx_add(Y, fc.fx_scale(up(fc.fx_mul(E, Y)), e1)); Z1 = fc.fx_scale(up(fc.fx_add(Z, fc.fx_scale(up(fc.fx_mul(E, Z)), e1))), e)
        R1 = fc.fx_scale(up(fc.fx_add(P, E, 1, -2)), e1)
        s.fx = dict(c=c, W=W, G=G, Y1=Y1, Z1=Z1, R1=R1, Z=Z, Y=Y, E=E, P=P)
        s.arr = {k: fc.field_array(v) for k, v in s.fx.items()}; s.rem = {k: float(v.e) for k, v in s.fx.items()}
fl = PFields(fb._Unpickler(open(pk, "rb")).load()); J, Lm, N1 = 90, 216, 140; print("e", float(fl.e), "omega", fl.omega, flush=True)
ff.FFTMats.fft = "own"; ff.FFTMats.cap = 3e-14; ff.FFTMats.group = 24
t0 = time.time(); mt = ff.FFTMats(fb.FloatFields(fl, N1), J, M2, Lm, N1, tol=1e-15); print(f"section {time.time() - t0:.0f} s nc {mt.nc}", flush=True)
out = dict(fields=pk, M2=M2, section_s=time.time() - t0)
for M in (29, 33):
    t0 = time.time(); fwh = fb.fwh; W = fwh.Whole(mt, J, M, fwh.wfun("H", 2.0, 90.0)); dag, a = W.block(); n = W.n
    idx = W.cx[W.cx < mt.nc - 1]; parts = []
    for sg in (1, -1): Vb = W.cols(idx, sg, W.rb); G, bd, _ = bn.product_float(W.X[:, :n], Vb, W.wB, W.wc[idx]); parts.append(G)
    bN = fwh.opnorm(np.concatenate(parts, axis=1)); c = W.c_norm(); d = W.d_norm()
    out[str(M)] = dict(n=n, a=a, a_dag=dag, bN=bN, c=c, dN=d); print(M, out[str(M)], f"{time.time() - t0:.0f} s", flush=True)
json.dump(out, open(outp, "w"), indent=1)
