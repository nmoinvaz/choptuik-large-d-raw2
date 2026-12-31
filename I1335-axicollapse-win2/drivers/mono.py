import subprocess, sys
import numpy as np
X = 'C:/Users/nathan/Source/out-axicollapse/target/release/axi_collapse.exe'
opts = sys.argv[1:]
out = subprocess.run([X, 'monodromy', *opts], capture_output=True, text=True, check=True).stdout.split('\n')
nl, nf = map(int, out[0].split())
cols = [np.array(list(map(float, l.split()))) for l in out[1:] if l]
M = np.array(cols).T
size = M.shape[0]
nodes = size // (nl + nf)
w, v = np.linalg.eig(M)
idx = np.argsort(-np.abs(w))
line = f'max |mu| over one period (4 steps): {np.abs(w).max():.5f}'
for k in idx[:3]:
    i = np.abs(v[:, k]).argmax()
    where = f'psi node {i // nl} k {i % nl}' if i < nodes * nl else f'f node {(i - nodes*nl) // nf} k {(i - nodes*nl) % nf}'
    line += f' | {w[k]:.4f} {where}'
print(line)
