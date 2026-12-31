"""cards.py: what one shape does to a sphere during one echo, from an eigenvector saved by grid_y.py (VEC). K is the relative change of the sphere's size: radius 1 + eps K(tau) Y(theta) / 2, the overall growth or decay taken out."""
import numpy as np
def load(path, xs=0.5):
    d = np.load(path); lam, v, x, w, D, m, l = complex(d["lam"]), d["vec"], d["x"], float(d["w"]), float(d["D"]), d["m"], int(d["l"]); o = int(d["K"][0]); Nx = len(x)
    f = np.array([v[o + i * Nx:o + (i + 1) * Nx] for i in range(len(m))]) * x[None, :] ** l       # (harmonic, x)
    k = np.argsort(x); amp = np.array([np.interp(xs, x[k], q[k].real) + 1j * np.interp(xs, x[k], q[k].imag) for q in f]); im = lam.imag
    T = 2 * np.pi / w; z = lambda t: complex(np.sum(amp * np.exp(1j * (m * w + im) * t)))
    ts = np.linspace(0, T, 241); val = np.array([z(t) for t in ts]); j = int(np.argmax(np.abs(val))); ph = np.exp(-1j * np.angle(val[j]))
    return dict(D=D, lam=lam, T=T, t0=ts[j], f=lambda t: (z(t) * ph).real / abs(val[j]), profile=lambda t: ((f * np.exp(1j * (m * w + im) * t)[:, None]).sum(0) * ph).real, x=x, w=w)
def outline(svg, cx, cy, r, a, D, col, eps=0.42):
    th = np.linspace(0, 2 * np.pi, 97); c = np.cos(th); Y = ((D - 1) * c ** 2 - 1) / (D - 2); q = r * (1 + eps * a * Y)
    pts = " ".join(f"{cx + s * np.sin(t):.1f},{cy - s * np.cos(t):.1f}" for s, t in zip(q, th))
    svg.add(f'<polygon points="{pts}" fill="{col}" fill-opacity="0.25" stroke="{col}" stroke-width="2"/>')
if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        s = load(p); print(p.split("/")[-1], "lam", s["lam"], "K over one echo:", " ".join(f"{s['f'](s['t0'] + s['T'] * j / 8):+.2f}" for j in range(9)))
        k = np.argsort(s["x"]); pr = np.abs(s["profile"](s["t0"]))[k]; print("   |K| at x:", " ".join(f"{a:.2f}:{b / pr.max():.2f}" for a, b in zip(s["x"][k], pr) if a < 1.1))
