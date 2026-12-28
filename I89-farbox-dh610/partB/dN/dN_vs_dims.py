"""d_N and c at J 30 on sections with the node's dims (M2 158, Lm 216) and the reference's (M2 167, Lm 225), blocks M 29 and 33"""
import sys, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
J, N1 = int(sys.argv[1]), int(sys.argv[2]); fields = sys.argv[3]; sys.argv = sys.argv[:1]
import far_box_fft as ff
import far_weighted_block as fb
fl = fb.load_fields(fields); ff.FFTMats.fft = "own"
for M2, Lm in ((158, 216), (167, 225)):
    t0 = time.time(); mt = ff.FFTMats(fb.FloatFields(fl, N1), J, M2, Lm, N1, tol=1e-15); print(f"section M2 {M2} Lm {Lm} {time.time() - t0:.0f} s nc {mt.nc}", flush=True)
    for M in (29, 33):
        W = fb.fwh.Whole(mt, J, M, fb.fwh.wfun("H", 2.0, 90.0)); W.block(); print(f"J {J} M2 {M2} Lm {Lm} M {M} n {W.n}: d_N {W.d_norm():.7f} c {W.c_norm():.9f}", flush=True)
