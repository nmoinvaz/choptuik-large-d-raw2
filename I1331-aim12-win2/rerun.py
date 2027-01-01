# reruns every border of final/ with the present aim_tune.py into g1/, 8 processes of one thread: python rerun.py
import glob, json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor

root = 'C:/Users/nathan/Source/out-aim12'
code = 'D:/Worktrees/choptuik-large-d/aim12/solver/matter/aim_tune.py'
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONPATH=root + '/pylib')
os.makedirs(root + '/g1', exist_ok=True)


def command(j):
    a = ['D:/choptuik-lowd28/venv/Scripts/python.exe', '-B', '-W', 'ignore', code, 'border', '--refs=refs/refs_J80.npz', f"--J={j['J']}",
         f"--name={j['name']}", '--out=g1', f"--sol={j['sol']}", f"--mode={j['mode']}", f"--eps={j['eps']!r}", f"--cut={j['cut']!r}",
         f"--margin={j['margin']!r}"]
    if j['dd']:
        a += ['--dd', f"--mid={j['lo']}", '--width=3e-8', '--tol=1e-22']
    elif j['aim']:
        a += [f"--aim={j['aim']!r}"]
    elif j['mutate']:
        a += [f"--mutate={j['mutate']}"]
    else:
        a += ['--width=0.003']
    return a


def run(j):
    t = time.time()
    with open(f"{root}/g1/{j['name']}.log", 'w') as h:
        r = subprocess.run(command(j), cwd=root, env=env, stdout=h, stderr=subprocess.STDOUT,
                           creationflags=subprocess.IDLE_PRIORITY_CLASS)
    print(f"{j['name']} exit {r.returncode} [{time.time() - t:.0f} s]", flush=True)


jobs = [json.load(open(p)) for p in glob.glob(root + '/final/*/border.json')]
jobs.sort(key=lambda j: (-j['dd'], -j['J'], j['name']))
print(len(jobs), 'runs', flush=True)
with ThreadPoolExecutor(8) as ex:
    list(ex.map(run, jobs))
