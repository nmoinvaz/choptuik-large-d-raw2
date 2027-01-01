"""runner.py ROUND WORKERS MARGIN f64|dd|both NAME:J:MODE:EPS:WIDTH ...: for each start of solution 3 the float64 border (p up from
-WIDTH) into ROUND_f64/NAME, and the double-double border from it into ROUND/NAME, below normal priority, one thread each"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = 'C:/Users/nathan/Source/out-aim3'
CODE = 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter/aim_three.py'
PY = 'C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe'
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONUTF8='1')


def run(args, log):
    with open(log, 'w') as h:
        return subprocess.run([PY, '-B', CODE] + args, cwd=ROOT, env=ENV, stdout=h, stderr=subprocess.STDOUT,
                              creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS).returncode


def job(spec, round_, margin, stage):
    name, J, mode, eps, width = spec.split(':')
    t = time.time()
    base = ['border', '--cone=cone/s3_zero14.txt', f'--refs=refs/refs3_J{J}.npz', f'--J={J}', f'--mode={mode}', f'--eps={eps}', f'--name={name}', f'--margin={margin}']
    f64 = f'{round_}_f64'
    if stage != 'dd' and not (stage == 'auto' and J == '60'):
        rc = run(base + [f'--out={f64}', f'--width={width}'], f'{f64}/{name}.log')
        print(f'{name} f64 exit {rc} [{time.time() - t:.0f} s] {time.strftime("%H:%M", time.gmtime())}', flush=True)
        if rc or stage == 'f64':
            return
    mid = json.load(open(f'{ROOT}/{f64}/{name}/border.json'))['lo']
    rc = run(base + [f'--out={round_}', '--dd', f'--mid={mid}', '--width=3e-8', '--tol=1e-22'], f'{round_}/{name}.log')
    print(f'{name} dd exit {rc} [{time.time() - t:.0f} s] {time.strftime("%H:%M", time.gmtime())}', flush=True)


if __name__ == '__main__':
    round_, workers, margin, stage, specs = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5:]
    os.chdir(ROOT)
    os.makedirs(round_, exist_ok=True)
    os.makedirs(round_ + '_f64', exist_ok=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(lambda s: job(s, round_, margin, stage), specs))
    print('done', flush=True)
