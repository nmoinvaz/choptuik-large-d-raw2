"""peak memory and time of the certified d_N stage's matrix work (far_box_node: dense_sym then op_upper) on random data of the real shapes for block M; arguments M [threads]. Shapes from mem_shapes.py (J 90, N1 140, Lm 216, M2 158)"""
import sys, time, resource, numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv")
import far_weighted_block as fb
M = int(sys.argv[1]); J, N1, Lm, M2 = 90, 140, 216, 158
rows = (N1 + 1) * Lm; ncol = (J + 2) * (M2 // 2) + 1; nb = (J + 1) * (M + 1); r = rows - nb; idx = ncol - 1 - (J + 1) * ((M + 1) // 2)
rss = lambda: resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20
rng = np.random.default_rng(1); t0 = time.time()
A = (rng.standard_normal((r, idx)) + 1j * rng.standard_normal((r, idx))).astype(np.complex128) * 1e-3
perm = rng.permutation(r)
Dm = np.concatenate([A, A.conj()[perm]], axis=1); del A
print(f"M {M} Dm {Dm.shape} built {time.time() - t0:.0f} s, max RSS {rss():.2f} GiB", flush=True)
t0 = time.time(); ub, fl = fb.op_upper(Dm); print(f"op_upper {ub:.6e} float {fl:.6e} {time.time() - t0:.0f} s, max RSS {rss():.2f} GiB", flush=True)
