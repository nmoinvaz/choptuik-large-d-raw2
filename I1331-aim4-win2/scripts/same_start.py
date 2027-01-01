# the start data of two trees, bit for bit where both accept the margin; past it only the new tree answers
import sys, numpy as np, importlib
old, new = sys.argv[1], sys.argv[2]
def load(tree):
    for m in ('aim_tune_d4', 'aim_tune', 'one_strength'):
        sys.modules.pop(m, None)
    sys.path.insert(0, tree + '/solver/matter')
    import aim_tune_d4 as T, aim_tune as A
    sys.path.pop(0)
    return T, A
R = dict(np.load('refs240/refs_J240.npz'))
cases = [(J, mode, eps, m) for J in (160, 320) for mode, eps in ((2, -1e-3), (3, 1e-4), (1, 0.0)) for m in (1, 1.5, 1.75, 1.76)]
T, A = load(old); a = [A.start(R, A._flow(J), 2, mo, e, m) for J, mo, e, m in cases]
T, A = load(new); b = [A.start(R, A._flow(J), 2, mo, e, m) for J, mo, e, m in cases]
bad = sum(not np.array_equal(x, y) for x, y in zip(a, b))
print(f"{len(cases)} starts, {bad} differ; keep2 {float(R['keep2']):.4f}, data end at {1 / float(R['keep2']):.3f} cones")
F = A.start(R, A._flow(320), 2, 3, 1e-4, 2.5)
print(f"margin 2.5: finite {np.isfinite(F).all()}, largest |phi| {np.abs(F).max():.4f} (at 1.75: {np.abs(b[cases.index((320, 3, 1e-4, 1.75))]).max():.4f})")
sys.exit(1 if bad else 0)
