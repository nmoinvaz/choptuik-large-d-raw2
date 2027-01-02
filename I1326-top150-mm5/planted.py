"""the center (power 0) of leap's start against the solved states: no solve, the same formula as ladder_climb.leap
for the center.  137's and 150's truth is the iterate after one Newton step (off by about the square of the step)"""
import numpy as np

K5 = "/Users/nathan/Source/out-k500/up"
PATHS = {m: f"{K5}/n{m}.txt" for m in (50, 55, 60, 65, 70, 75, 80, 90, 100, 110, 125)}
PATHS[137] = "up/x137.txt.part.it"
PATHS[150] = "failed150/x150.txt.part.it"


def row0(p):
    with open(p) as f:
        t = f.read(400000).split()
    if t[3] == "draft":
        del t[3]
    M, w = int(t[0]), float(t[3])
    K = (M + 1) // 2
    x = np.array(t[4 : 4 + 4 * K], float).reshape(2, K, 2)
    return w, x[:, :, 0] + 1j * x[:, :, 1]


S = {m: row0(p) for m, p in PATHS.items()}
K = 61


def pad(a):
    p = np.zeros((2, K), complex)
    p[:, : a.shape[1]] = a[:, :K]
    return p


def start(n, near, w=None, var=lambda m, w: w**-2):
    x = np.array([np.sqrt(m + 1.0) for m in near])
    if w is None:
        c2 = np.polyfit(x - x[-1], [S[m][0] ** 2 for m in near], len(near) - 1)
        w = np.sqrt(np.polyval(c2, np.sqrt(n + 1.0) - x[-1]))
    t = {m: var(m, S[m][0]) for m in near}
    s = var(n, w)
    c = {m: np.prod([(s - t[j]) / (t[m] - t[j]) for j in near if j != m]) for m in near}
    p = np.array([[1.0], [2.0]])
    return w, sum(c[m] * pad(S[m][1]) / S[m][0] ** p for m in near) * w**p


def err(n, near, **kw):
    w, y = start(n, near, **kw)
    d = y - pad(S[n][1])
    return w - S[n][0], np.abs(d).max(), d


if __name__ == "__main__":
    print("calibration: the first step's center as the solver printed it")
    for n, near, seen in (
        (110, (60, 70, 80, 90, 100), 8.02e-5),
        (125, (70, 80, 90, 100, 110), 8.78e-5),
        (125, (90, 100, 110), 2.10e-3),
        (137, (80, 90, 100, 110, 125), 5.85e-4),
        (150, (100, 110, 125), 4.03e-3),
    ):
        dw, e, d = err(n, near)
        k = np.unravel_index(np.abs(d).argmax(), d.shape)
        print(f"{n} from {near}: start less truth: omega {dw:+.2e} center {e:.2e} (field {k[0]}, harmonic row {k[1]})"
              f"  solver's {seen:.2e}")
