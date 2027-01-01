export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/law/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; nice -n 10 $P miss_branch.py line $S $E "$@" --top=22 --procs=3; echo "exit $?"; }
run data/miss_line_n13_J170_M21.csv --x=13:15.5:0.05 --J=170 --M=21
run data/miss_line_n18_J270.csv --x=18:20.5:0.05 --J=270
run data/miss_line_n18_J320.csv --x=18:20.5:0.05 --J=320
run data/miss_line_n18_J270_M21.csv --x=18:20.5:0.05 --J=270 --M=21
echo "$(date -u '+%F %H:%M:%S') lines3 done"
