export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
date -u '+%F %H:%M:%S'
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python miss_branch.py scan /Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states /Users/nathan/Source/out-branch/ladder.bin /Users/nathan/Source/out-branch/scan_shift.csv /Users/nathan/Source/out-branch/scan_shift_roots.csv --mutate=shift --trials=1 --procs=1
echo "exit $?"; date -u '+%F %H:%M:%S'
