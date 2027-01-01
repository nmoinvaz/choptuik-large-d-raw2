export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/law/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; nice -n 10 $P miss_branch.py zeros $S $E "$@" --top=22 --procs=$PROCS; echo "exit $?"; }
PROCS=1
run data/miss_zeros_J100_M13.csv --J=100
run data/miss_zeros_J140_M13.csv --J=140
run data/miss_zeros_J100_M17.csv --J=100 --M=17
run data/miss_zeros_J100_M21.csv --J=100 --M=21
echo "$(date -u '+%F %H:%M:%S') zeros done"
