export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; O=/Users/nathan/Source/out-branch
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
echo "$(date -u '+%F %H:%M:%S') start $*"
nice -n 10 $P miss_share.py check $O/law/states data/miss_share.csv "$@"
echo "exit $?"; date -u '+%F %H:%M:%S'
