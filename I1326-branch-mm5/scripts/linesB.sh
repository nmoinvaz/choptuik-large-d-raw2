export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/law/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; nice -n 10 $P miss_branch.py line $S $E "$@" --x=8:11.5:0.05 --size=1.8 --top=22 --procs=2; echo "exit $?"; }
run data/miss_line_late_J120.csv --J=120
run data/miss_line_late_J150.csv --J=150
echo "$(date -u '+%F %H:%M:%S') linesB done"
