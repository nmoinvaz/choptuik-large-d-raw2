import numpy as np, time, sys
from flint import arb, acb, ctx
def tw(n, sign):
    ctx.prec = 120
    out = np.empty(n, complex)
    for k in range(n):
        z = (acb(0, sign * 2) * arb.pi() * k / n).exp(); out[k] = complex(float(z.real.mid()), float(z.imag.mid()))
    return out
_cache = {}
def fmat(r, sign):
    key = ("F", r, sign)
    if key not in _cache:
        w = tw(r, sign); k = np.arange(r); W = w[np.outer(k, k) % r]
        _cache[key] = np.ascontiguousarray(np.block([[W.real, -W.imag], [W.imag, W.real]]))
    return _cache[key]
def twmat(nrem, r, sign):
    key = ("T", nrem, r, sign)
    if key not in _cache:
        m = nrem // r; w = tw(nrem, sign); W = w[(np.arange(r)[:, None] * np.arange(m)[None, :]) % nrem]
        _cache[key] = (np.ascontiguousarray(W.real[None, :, :, None]), np.ascontiguousarray(W.imag[None, :, :, None]))
    return _cache[key]
def dft_axis(Z, radices, sign):
    """Z (2, n, B) float64 -> (2, n, B) DFT along axis 1"""
    _, n, B = Z.shape; S = Z; nrem = n; D = 1
    for r in radices:
        m = nrem // r; Fb = fmat(r, sign)
        G = np.matmul(Fb, S.reshape(2 * r, m * D * B)).reshape(2, r, m, D * B)
        if m == 1:
            S = G.reshape(2, 1, r, D * B)       # (2, m=1, k, D*B)
            nrem = 1; D *= r; continue
        wr, wi = twmat(nrem, r, sign)
        gr, gi = G[0], G[1]                      # (r, m, DB)
        N = np.empty((2, m, r, D * B)); a = np.empty((r, m, D * B))
        xr = gr; xi = gi; wr_ = wr[0]; wi_ = wi[0]
        np.multiply(xr, wr_, out=N[0].transpose(1, 0, 2)); np.multiply(xi, wi_, out=a); N[0].transpose(1, 0, 2)[...] -= a
        np.multiply(xr, wi_, out=N[1].transpose(1, 0, 2)); np.multiply(xi, wr_, out=a); N[1].transpose(1, 0, 2)[...] += a
        S = N; nrem = m; D *= r
    return S.reshape(2, n, B)
if __name__ == "__main__":
    n = int(sys.argv[1]); B = int(sys.argv[2]); rad = [int(v) for v in sys.argv[3].split(",")]
    rng = np.random.default_rng(0); x = rng.standard_normal((n, B)) + 1j * rng.standard_normal((n, B)); Z = np.stack([x.real, x.imag], 0)
    t = time.time(); Y = dft_axis(Z, rad, -1); t1 = time.time() - t
    t = time.time(); R = np.fft.fft(x, axis=0); t2 = time.time() - t
    got = Y[0] + 1j * Y[1]; print("time", t1, "numpy", t2, "relerr", np.linalg.norm(got - R) / np.linalg.norm(R))
