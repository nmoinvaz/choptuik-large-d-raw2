import sys, os, glob, shutil, importlib.util
sp = importlib.util.spec_from_file_location('wp', '/home/nathan/Worktrees/choptuik-large-d/wall/solver/newmath/wall_period.py')
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
k, dst, *srcs = sys.argv[1:]
os.makedirs(dst, exist_ok=True)
for src in srcs:
    bad = m.failed(src)
    for p in glob.glob(f'{src}/s{k}_*_G1.txt'):
        if os.path.basename(p) not in bad:
            shutil.copy(p, dst)
    print(src, len(bad), 'failed')
