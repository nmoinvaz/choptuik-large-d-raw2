"""arrays of the d_N stage (far_weighted_block.dense_sym, op_upper, verified_pd) from the index sets, for block M: sizes in GB (1e9) and GiB; node8's measured peak 36.03 GiB at M 29, 10.55 GiB before the stage"""
import numpy as np
J, N1, Lm, M2 = 90, 140, 216, 158
rows = (N1 + 1) * (Lm)                       # (N1 + 1) powers x odd harmonics |mu| <= Lm (both signs)
ncol = (J + 2) * (M2 // 2) + 1               # (J + 2) powers x positive odd harmonics <= M2, plus omega
G = 1e9; GiB = 2.0 ** 30
def stage(M, base=10.55 * GiB / 1e9):
    nb = (J + 1) * (M + 1); r = rows - nb; cb = (J + 1) * ((M + 1) // 2); idx = ncol - 1 - cb; c = 2 * idx; m = min(r, c); sq = 16e-9
    Dm = 16 * r * c / G; H = 16 * m * m / G; emb = 8 * (2 * m) ** 2 / G
    peak_inside = Dm + H + emb + 3 * emb       # Dm, H, Hs, then A, c*eye, B (or B, L) of verified_pd
    return dict(M=M, n=nb, rows_outside=r, cols_outside=idx, Dm_shape=(r, c), Dm_GB=Dm, H_GB=H, embed_GB=emb, stage_GB=peak_inside, peak_GiB_model=base + peak_inside * 1e9 / GiB)
ref = stage(29); k = 36.03 / ref["peak_GiB_model"]
for M in (29, 33, 37, 41):
    s = stage(M); print(f"M {M}: n {s['n']}, Dm {s['Dm_shape']} {s['Dm_GB']:.2f} GB, H {s['H_GB']:.2f} GB, real embedding {s['embed_GB']:.2f} GB each (x4 live), stage {s['stage_GB']:.1f} GB, peak model {s['peak_GiB_model']:.1f} GiB, scaled to the measured {s['peak_GiB_model'] * k:.1f} GiB")
print("rows", rows, "ncol", ncol, "(node8: n 2730, nc 7269)")
