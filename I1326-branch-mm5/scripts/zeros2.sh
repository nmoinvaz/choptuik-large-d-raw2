export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/law/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; nice -n 10 $P miss_branch.py zeros $S $E "$@" --top=22 --procs=1; echo "exit $?"; }
run data/miss_zeros_J140_M13.csv --J=140
run /Users/nathan/Source/out-branch/zeros_short.csv --J=100 --mutate=short
echo "$(date -u '+%F %H:%M:%S') zeros2 done"
