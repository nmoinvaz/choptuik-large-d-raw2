export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
echo "$(date -u '+%F %H:%M:%S') start"
nice -n 10 $P miss_branch.py bound $S $E data/miss_branch_bound.csv --points=3.5:1.2,0.5:-2.4,5.5:2.4,0.5:2.4,5.5:-2.4,3.5:0 --procs=1
echo "exit $?"; date -u '+%F %H:%M:%S'
echo "$(date -u '+%F %H:%M:%S') far"
nice -n 10 $P miss_branch.py bound $S $E /Users/nathan/Source/out-branch/bound_far.csv --points=3.5:1.2 --procs=1 --mutate=far
echo "exit $?"; date -u '+%F %H:%M:%S'
