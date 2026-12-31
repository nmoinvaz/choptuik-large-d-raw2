# their values on each constant-tau line of a surface plot of paper II, against a profile.csv of mine
import csv, math, re, sys, zlib
import numpy as np
pdf, profile, field, eps = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
data = open(pdf, 'rb').read()
body = b''
for m in re.finditer(rb'stream\r?\n(.*?)endstream', data, re.S):
    try:
        s = zlib.decompressobj().decompress(m.group(1))
    except zlib.error:
        continue
    body = max(body, s, key=len)
t = body.decode('latin1')
lines = []
for m in re.finditer(r'((?:-?[\d.]+\s+-?[\d.]+\s+[ml]\s+)+)S', t):
    lines.append(np.array(re.findall(r'(-?[\d.]+)\s+(-?[\d.]+)\s+[ml]', m.group(1)), float))
# corners of the box and ticks of the z axis, from the listing of the axis paths
slope = 4.398 / 188.5
theirs = []
for p in lines:
    X, Y = p[:, 0], p[:, 1]
    if len(p) < 20 or abs(Y[0] - (111.75 + (X[0] - 77.5) * slope)) > 0.25:
        continue
    tau = 14 - (X[0] - 77.5) / 188.5 * 16
    xi = (X - X[0]) / 16.5
    if xi.max() > 1.05 or np.any(np.diff(xi) <= 0):
        continue
    z = (111.75 + (14 - tau) / 16 * 4.398 - 50.551 * xi - Y) / 243.0
    theirs.append((tau, xi, z))
theirs.sort(key=lambda a: a[0])
print(f'{len(theirs)} constant-tau lines, tau {theirs[0][0]:.2f} to {theirs[-1][0]:.2f}, xi up to {max(a[1].max() for a in theirs):.3f}')
rows = list(csv.DictReader(open(profile)))
mine = {}
for r in rows:
    mine.setdefault(float(r['tau']), {})[float(r['x'])] = float(r[field])
taus = np.array(sorted(mine))
xs = np.array(sorted(mine[taus[0]]))
table = np.array([[mine[s].get(x, np.nan) for x in xs] for s in taus])
def value(tau, xi):
    col = np.array([np.interp(tau, taus, table[:, j]) for j in range(len(xs))])
    return np.interp(xi, np.concatenate([[0], xs]), np.concatenate([[0], col])) * math.exp(0.03 * tau) / eps
for lo, hi in ((0.1, 0.35), (0.35, 0.65), (0.65, 1.0)):
    a, b = [], []
    for tau, xi, z in theirs:
        if -1.0 <= tau <= 2.0:
            use = (xi > lo) & (xi <= hi) & np.isfinite(value(tau, xi))
            a += list(z[use]); b += list(value(tau, xi[use]))
    a, b = np.array(a), np.array(b)
    k = float(a @ b / (b @ b))
    print(f'  xi {lo}-{hi}: {len(a)} points, rms theirs {np.sqrt(np.mean(a*a)):.4f} mine {np.sqrt(np.mean(b*b)):.4f}, '
          f'best theirs = {k:.3f} x mine, correlation {np.corrcoef(a, b)[0, 1]:.4f}')
print('  their surface, max and min over xi:')
for t0 in (-0.05, 1.08, 1.77, 2.62, 3.37):
    near = sorted(theirs, key=lambda a: abs(a[0] - t0))[:5]
    print(f'    tau {t0:5.2f}: min {min(a[2].min() for a in near):+.4f} max {max(a[2].max() for a in near):+.4f}, '
          f'largest at xi {max(near, key=lambda a: np.abs(a[2]).max())[1][np.argmax(np.abs(max(near, key=lambda a: np.abs(a[2]).max())[2]))]:.2f}')
