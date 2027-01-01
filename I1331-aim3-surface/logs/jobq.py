"""jobq.py: float64 borders that each take the slot of one J 80 run of runner.py as it ends (five slots, no more processes than
before).  A job: FOLDER MARGIN NAME:J:MODE:EPS:WIDTH[:key=value]"""
import os
import queue
import subprocess
import threading
import time

ROOT = 'C:/Users/nathan/Source/out-aim3'
CODE = 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter/aim_three.py'
PY = 'C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe'
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONUTF8='1')
SLOTS = [None, None] + [f's3_{s}_J80' for s in ('e0', 'm1_e1e-3', 'm2_e1e-3')]   # None: free now (the negative-sign J 80 runs were stopped)


def jobs():
    for m in (1, 2):
        for tag, eps in (('e1e-2', '1e-2'), ('n1e-2', '-1e-2')):
            yield 'ctrl', '1.4', f's3_m{m}_{tag}:60:{m}:{eps}:0.4:step=0.01'
    for name, mode, eps, aim in (('s3_m1_e1e-3', 1, '1e-3', 0.845984), ('s3_m1_n1e-3', 1, '-1e-3', 0.911187), ('s3_m2_e1e-3', 2, '1e-3', 0.830739)):
        yield 'ctrl', '1.4', f'{name}:60:{mode}:{eps}:0.05:aim={aim}'
    for q in ('3e-4', '-3e-4', '3e-5', '-3e-5', '1e-4', '-1e-4', '3e-3', '-3e-3'):
        yield 'q', '1.4', f"s3_m2_q{q}:60:2:{q}:0.02"
    for m in (1, 2):
        for tag, eps in (('e1e-2', '1e-2'), ('n1e-2', '-1e-2')):
            yield 'ctrl12', '1.2', f's3_m{m}_{tag}:60:{m}:{eps}:0.4:step=0.01'


def one(folder, margin, spec):
    name, J, mode, eps, width = spec.split(':')[:5]
    extra = [f'--{v}' for v in spec.split(':')[5:]]
    os.makedirs(f'{ROOT}/{folder}', exist_ok=True)
    args = ['border', '--cone=cone/s3_zero14.txt', f'--refs=refs/refs3_J{J}.npz', f'--J={J}', f'--mode={mode}', f'--eps={eps}',
            f'--name={name}', f'--margin={margin}', f'--out={folder}', f'--width={width}'] + extra
    t = time.time()
    with open(f'{ROOT}/{folder}/{name}{"_aim" if any(v.startswith("--aim") for v in extra) else ""}.log', 'w') as h:
        d = name + ('_aim' if any(v.startswith('--aim') for v in extra) else '')
        args = [a if not a.startswith('--name=') else f'--name={d}' for a in args]
        rc = subprocess.run([PY, '-B', CODE] + args, cwd=ROOT, env=ENV, stdout=h, stderr=subprocess.STDOUT,
                            creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS).returncode
    print(f'{folder} {name} {" ".join(extra)} exit {rc} [{time.time() - t:.0f} s] {time.strftime("%H:%M", time.gmtime())}', flush=True)


def slot(held, todo):
    if held is None:
        return work(todo)
    rc = subprocess.run(['wait-arriba', 'file', f'{ROOT}/c1/{held}/border.json', '--timeout', '4h'], capture_output=True).returncode
    print(f'slot of {held} free (wait exit {rc}) {time.strftime("%H:%M", time.gmtime())}', flush=True)
    if rc:
        return
    work(todo)


def work(todo):
    while True:
        try:
            job = todo.get_nowait()
        except queue.Empty:
            return
        one(*job)


if __name__ == '__main__':
    os.chdir(ROOT)
    todo = queue.Queue()
    for j in jobs():
        todo.put(j)
    threads = [threading.Thread(target=slot, args=(s, todo)) for s in SLOTS]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print('done', flush=True)
