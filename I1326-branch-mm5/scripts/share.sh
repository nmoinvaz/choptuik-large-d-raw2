export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
echo "$(date -u '+%F %H:%M:%S') start $1"
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python miss_share.py run /Users/nathan/Source/out-branch/law/states data/miss_share.csv --keep=/Users/nathan/Source/out-branch/share_r3 --procs=$1
echo "exit $?"; date -u '+%F %H:%M:%S'
