export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; $P miss_branch.py line $S $E "$@" --procs=3; echo "exit $?"; }
run data/miss_line_J44.csv
run data/miss_line_J30.csv --J=30
run data/miss_line_J60.csv --J=60
run data/miss_line_M17.csv --M=17
run data/miss_line_high.csv --x=8:12:0.05 --top=9
echo "$(date -u '+%F %H:%M:%S') lines done"
