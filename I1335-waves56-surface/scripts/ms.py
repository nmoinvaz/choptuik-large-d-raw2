import sys, time, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv, sys.argv = sys.argv, sys.argv[:1]
import ring_map as M
import light_rays as lr
sys.argv = argv
np.seterr(all="ignore")

def flow(bg, t0, T, z, nsteps):
    B = z.shape[1]; h = T / nsteps
    P = np.zeros((2, 2, B), complex); P[0, 0] = P[1, 1] = 1; ang = np.zeros(B, complex)
    def f(t, z, P):
        X, Y, Ph, J = lr.field_y(bg, t, z[0], z[1]); return np.stack([X, Y]), np.einsum("ijb,jkb->ikb", J, P), Ph
    for k in range(nsteps):
        t = t0 + k * h
        a = f(t, z, P); b = f(t + h / 2, z + h / 2 * a[0], P + h / 2 * a[1]); c = f(t + h / 2, z + h / 2 * b[0], P + h / 2 * b[1]); d = f(t + h, z + h * c[0], P + h * c[1])
        z = z + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); P = P + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); ang = ang + h / 6 * (a[2] + 2 * b[2] + 2 * c[2] + d[2])
    return z, P, ang

def shoot(bg, starts, S=12, per=20, it=40):
    """multiple shooting from the constant paths at the starts (2, B): (x, y) at the S times, turns, trace"""
    B = starts.shape[1]; T = bg.Delta / 2; Z = np.repeat(starts[None, :, :], S, 0).astype(complex)
    for i in range(it):
        E = np.empty_like(Z); J = np.empty((S, 2, 2, B), complex); ang = 0
        for j in range(S):
            E[j], J[j], a = flow(bg, j * T / S, T / S, Z[j], per); ang = ang + a
        F = E - np.roll(Z, -1, 0)
        res = np.abs(F).max((0, 1))
        done = res < 1e-10
        A = np.zeros((B, 2 * S, 2 * S), complex)
        for j in range(S):
            A[:, 2 * j:2 * j + 2, 2 * j:2 * j + 2] = np.moveaxis(J[j], 2, 0)
            k = (j + 1) % S
            A[:, 2 * j:2 * j + 2, 2 * k:2 * k + 2] -= np.eye(2)
        ok = np.isfinite(A).all((1, 2)) & np.isfinite(F).all((0, 1))
        dz = np.zeros((S, 2, B), complex)
        for b in np.nonzero(ok & ~done)[0]:
            try:
                d = -np.linalg.solve(A[b], F[:, :, b].ravel()).reshape(S, 2)
            except np.linalg.LinAlgError:
                continue
            size = max((np.abs(d[:, 0]) / np.maximum(np.abs(Z[:, 0, b]), 0.02)).max() / 0.15, np.abs(d[:, 1]).max() / 0.25)
            dz[:, :, b] = d / max(1.0, size)
        Z = Z + dz
        if done.sum() > 4 and i > 12: break
    Phi = np.repeat(np.eye(2, dtype=complex)[:, :, None], B, 2)
    for j in range(S):
        Phi = np.einsum("ijb,jkb->ikb", J[j], Phi)
    return Z, ang / (2 * np.pi), Phi[0, 0] + Phi[1, 1], res

def starts_net(xs, ys, imx, imy):
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    return np.stack([X.ravel() * (1 + imx * 1j), Y.ravel() + imy * 1j])

if __name__ == "__main__":
    bg = M.Bg(argv[1], terms=int(argv[2]))
    st = np.concatenate([starts_net(np.linspace(0.15, 0.25, 5), np.linspace(-0.7, 0.1, 5), s * i, -s * j) for s in (1, -1) for i, j in ((0.15, 0.3), (0.3, 0.8))], 1)
    t = time.time()
    Z, turns, tr, res = shoot(bg, st, 8, 25, 40)
    got = []
    for b in np.nonzero(res < 1e-8)[0]:
        x = Z[:, 0, b]
        key = (np.round(turns[b].real, 5), np.round(abs(turns[b].imag), 5), np.round(tr[b].real, 2))
        if np.abs(x).min() < bg.lo or np.abs(x).max() > bg.X or key in [g[0] for g in got]:
            continue
        got.append((key, b))
    print("%.0f s, %d of %d starts converged, %d rays" % (time.time() - t, (res < 1e-8).sum(), len(res), len(got)))
    for key, b in sorted(got, key=lambda g: np.abs(Z[:, 0, g[1]]).mean()):
        x = Z[:, 0, b]
        print("  x0 %s y0 %s turns %s trace %s |x| %.3f..%.3f res %.0e" % (np.round(Z[0, 0, b], 5), np.round(Z[0, 1, b], 5), np.round(turns[b], 6), np.round(tr[b], 3), np.abs(x).min(), np.abs(x).max(), res[b]))
