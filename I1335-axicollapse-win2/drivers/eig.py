import subprocess, sys
import numpy as np
X = 'C:/Users/nathan/Source/out-axicollapse/target/release/axi_collapse.exe'
def run(*args):
    out = subprocess.run([X, 'jacobian', *args], capture_output=True, text=True, check=True).stdout.split('\n')
    size = int(out[0])
    J = np.array([[float(v) for v in out[1 + c].split()] for c in range(size)]).T
    return J
opts = sys.argv[1:]
d = dict(zip(opts[::2], opts[1::2]))
nr = int(d.get('--nr', 24)); nl = int(d.get('--nl', 3)); h = float(d.get('--rmax', 3.0)) / nr
J = run(*opts)
nodes = nr + 1
w, v = np.linalg.eig(J)
dt = 0.5 * h
z = w * dt
R = np.abs(1 + z + z**2/2 + z**3/6 + z**4/24)
idx = np.argsort(-R)
print('max |R(rk4)| at cfl .5:', R.max(), ' max Re(lambda) h:', (w.real.max()) * h, ' max |lambda| h:', np.abs(w).max() * h)
for k in idx[:4]:
    vec = np.abs(v[:, k])
    i = vec.argmax()
    if i < nodes * nl:
        where = f'psi node {i // nl} k {i % nl}'
    else:
        j = i - nodes * nl
        where = f'f node {j // (nl - 1)} k {j % (nl - 1)}'
    print(f'  lambda h = {w[k]*h:.4f}  |R| = {R[k]:.4f}  peak {where}')
