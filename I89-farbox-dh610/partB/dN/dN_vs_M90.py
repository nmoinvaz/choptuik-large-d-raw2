"""d_N and c of the block (J, M) on one section: only the block partition changes (planted question: does d_N fall when M rises?)"""
import sys, time
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
sys.argv = sys.argv[:1]
import far_box_fft as ff
import far_weighted_block as fb
fl = fb.load_fields("/home/nathan/Source/out-farblock/f90r.pkl")
J, M2, Lm, N1 = 90, 41, 216, 140
ff.FFTMats.fft = "own"; t0 = time.time(); mt = ff.FFTMats(fb.FloatFields(fl, N1), J, M2, Lm, N1, tol=1e-15); print(f"section {time.time() - t0:.0f} s nc {mt.nc}", flush=True)
for M in (25, 29, 33, 37, 41):
    W = fb.fwh.Whole(mt, J, M, fb.fwh.wfun("H", 2.0, 90.0)); W.block()
    print(f"J {J} M {M} n {W.n}: d_N {W.d_norm():.7f} c {W.c_norm():.7f} a_dag {W.a_dag:.6g}", flush=True)
