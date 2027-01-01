"""Copy this task's logs, result files and scripts into a raw-data folder.  Arguments: the folder."""
import os, shutil, sys

O = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = sys.argv[1]
SKIP_DIRS = {"target", "__pycache__"}
SKIP = {"reword.py", "hits.py", "hits.txt", "raw1_files.txt", "raw2_files.txt", "LARGE_D_WALL.main.md",
        "LARGE_D_WALL.before_wrap.md"}   # text of repository files, and lists of the raw repositories' own files
home = os.path.expanduser("~").encode()
n = 0
for top in ("r1", "r2", "r3", "r4", "r5"):
    for d, dirs, files in os.walk(os.path.join(O, top)):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f in SKIP or f.endswith(".bak"):
                continue
            src = os.path.join(d, f)
            dst = os.path.join(DEST, os.path.relpath(src, O))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            data = open(src, "rb").read()
            open(dst, "wb").write(data.replace(home + b"/", b"~/"))
            shutil.copymode(src, dst)
            n += 1
shutil.copy(os.path.join(O, "forecast.md"), os.path.join(DEST, "forecast.md"))
print(n + 1, "files")
