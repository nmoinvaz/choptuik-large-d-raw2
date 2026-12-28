"""float a, a_dag, b_N, c, d_N of the block (J 90, D 100, e = 1/98) for several M on one section of M2 columns: dN_M.py M2 OUT.json M1,M2,.. (the fields f90r.pkl)"""
import sys, time, json
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
M2, outp, Ms = int(sys.argv[1]), sys.argv[2], [int(v) for v in sys.argv[3].split(",")]; sys.argv = sys.argv[:1]
import numpy as np
import far_box_fft as ff, far_weighted_block as fb, far_box_bn as bn
fl = fb.load_fields("/home/nathan/Source/out-farblock/f90r.pkl"); J, Lm, N1 = 90, 216, 140
ff.FFTMats.fft = "own"; ff.FFTMats.cap = 3e-14; ff.FFTMats.group = 24
t0 = time.time(); mt = ff.FFTMats(fb.FloatFields(fl, N1), J, M2, Lm, N1, tol=1e-15); print(f"section {time.time() - t0:.0f} s nc {mt.nc}", flush=True)
out = dict(M2=M2, section_s=time.time() - t0, nc=mt.nc)
for M in Ms:
    t0 = time.time(); fwh = fb.fwh; W = fwh.Whole(mt, J, M, fwh.wfun("H", 2.0, 90.0)); dag, a = W.block(); n = W.n
    idx = W.cx[W.cx < mt.nc - 1]; parts = []
    for sg in (1, -1): Vb = W.cols(idx, sg, W.rb); G, bd, _ = bn.product_float(W.X[:, :n], Vb, W.wB, W.wc[idx]); parts.append(G)
    bN = fwh.opnorm(np.concatenate(parts, axis=1)); c = W.c_norm(); d = W.d_norm()
    out[str(M)] = dict(n=n, a=a, a_dag=dag, bN=bN, c=c, dN=d); print(M, out[str(M)], f"{time.time() - t0:.0f} s", flush=True)
    json.dump(out, open(outp, "w"), indent=1)
