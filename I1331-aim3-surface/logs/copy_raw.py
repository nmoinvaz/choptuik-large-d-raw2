"""copy_raw.py: copy this task's outputs into its folder of choptuik-large-d-raw2's worktree.  It only copies; the
double-double caches are left out."""
import glob
import os
import shutil

OUT = 'C:/Users/nathan/Source/out-aim3'
DEST = 'C:/Users/nathan/Worktrees/choptuik-large-d-raw2/I1331-aim3-surface/I1331-aim3-surface'
TREES = {'known': 'known', 'r1': 'void/r1', 'r1_f64': 'void/r1_f64', 'r2_f64': 'void/r2_f64', 'r3': 'void/r3',
         'r3_f64': 'void/r3_f64', 'c1': 'runs', 'c1_f64': 'runs_f64', 'c2_f64': 'runs_f64_m12', 'ctrl': 'ctrl', 'ctrl12': 'ctrl12',
         'q': 'q', 'q12': 'q12'}
FILES = {'refs': ('*.npz', '*.log'), 'cone': ('*.txt', '*.npz'), 'scan': ('*.csv',), 'logs': ('VOID.txt', '*.py', '*.sh', '*_driver.log', 'check*.log')}

os.chdir(OUT)
for src, dst in TREES.items():
    if os.path.isdir(src):
        shutil.copytree(src, f'{DEST}/{dst}', ignore=shutil.ignore_patterns('cache'), dirs_exist_ok=True)
for folder, patterns in FILES.items():
    os.makedirs(f'{DEST}/{folder}', exist_ok=True)
    for pattern in patterns:
        for path in glob.glob(pattern if folder == 'logs' else f'{folder}/{pattern}'):
            shutil.copy(path, f'{DEST}/{folder}/')
shutil.copy('forecast.md', DEST)
size = sum(os.path.getsize(os.path.join(d, f)) for d, _, names in os.walk(DEST) for f in names)
caches = [d for d, _, _ in os.walk(DEST) if os.path.basename(d) == 'cache']
print(f'{size / 1e6:.1f} MB, {len(caches)} cache folders')
